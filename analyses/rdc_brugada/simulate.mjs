// Run the compiled rules on two substrates. All randomness comes from rdc.
import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';

const [checkout, compiled] = process.argv.slice(2);
const {instantiate, encode} = await import(pathToFileURL(join(checkout, 'runtime/rd_runtime.mjs')));
const plan = JSON.parse(readFileSync(new URL('scenarios.json', import.meta.url)));
const meta = JSON.parse(readFileSync(join(compiled, 'model.json')));
const wasm = readFileSync(join(compiled, 'model.wasm'));
const code = name => encode(meta.cell_type, name);
const wall = code('wall');
const {width, height, expansion_x: junction} = plan;
const centre = Math.floor(height / 2);
const last = width - 2;

async function pace(geometry, reserve, seed) {
  const sim = await instantiate(wasm, meta);
  sim.configure(width, height);
  sim.setKernel('direct');
  sim.seed(seed);
  const grid = sim.grid();
  grid.fill(wall); // Padding prevents wrap-around edges from conducting.
  const rest = code(`ready(${reserve},0)`);
  const primed = code(`ready(${reserve},1)`);
  const tissue = [];
  for (let y = 1; y < height - 1; y++) {
    for (let x = 1; x <= last; x++) {
      if (y === centre || (geometry === 'expansion' && x >= junction)) {
        tissue.push(y * width + x);
        grid[y * width + x] = rest;
      }
    }
  }
  grid[centre * width + 1] = code(`fired(${reserve})`);
  const hasFired = i => grid[i] !== rest && grid[i] !== primed;
  const arrival = Array(width).fill(null);
  for (let step = 0; step <= plan.end_time / plan.observation_interval; step++) {
    const t = step * plan.observation_interval;
    if (step) sim.runUntil(t);
    for (const i of tissue) {
      const x = i % width;
      if (arrival[x] === null && hasFired(i)) arrival[x] = t;
    }
  }
  // A missing distal arrival is a block only if propagation actually stopped.
  const exhausted = code('fired(0)');
  for (const i of tissue) {
    if (hasFired(i) && grid[i] !== exhausted &&
        [i-1, i+1, i-width, i+width].some(j => grid[j] === rest || grid[j] === primed)) {
      throw Error(`Unfinished beat at the observation horizon: ${geometry}, seed ${seed}`);
    }
  }
  return {
    seed, neck_time: arrival[junction - 1], distal_time: arrival[last],
    tissue, fired_sites: tissue.filter(hasFired),
  };
}

for (const scenario of plan.scenarios) {
  for (const geometry of ['strand', 'expansion']) {
    const counts = Array(width * height).fill(null);
    const runs = [];
    for (let n = 0; n < plan.replicates; n++) {
      const {tissue, fired_sites, ...readouts} = await pace(geometry, scenario.reserve, plan.first_seed + n);
      if (n === 0) for (const i of tissue) counts[i] = 0;
      for (const i of fired_sites) counts[i]++;
      runs.push(readouts);
    }
    console.log(JSON.stringify({scenario: scenario.id, geometry, runs, counts}));
  }
}
