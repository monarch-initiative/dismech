---
reference_id: DOI:10.64898/2026.11.20.26368494
extractor_version: 1
title: Optimizing Exomiser to prioritize candidate genes underlying monogenic forms of common disease
authors:
- Jana Petrovska
- Isabel Rubio-Aliaga
- Dorian T’Sjoen
- Judith Van Wynsberghe
- Olivier Vanakker
- Johannes Münch
- Elena M. Cabello
- Olivier Bonny
- Carsten A. Wagner
- Ruxandra Bachmann-Gagescu
year: '2026'
doi: 10.64898/2026.11.20.26368494
content_type: full_text_pdf
is_preprint: true
peer_review_status: preprint
full_text_attempted: true
full_text_provider: openalex
full_text_url: "https://www.medrxiv.org/content/medrxiv/early/2026/11/23/2026.11.20.26368494.full.pdf"
oa_status: green
license: cc-by
local_pdf_path: files/DOI_10.64898_2026.11.20.26368494.pdf
full_text_access_type: open
---

# Optimizing Exomiser to prioritize candidate genes underlying monogenic forms of common disease
**Authors:** Jana Petrovska, Isabel Rubio-Aliaga, Dorian T’Sjoen, Judith Van Wynsberghe, Olivier Vanakker, Johannes Münch, Elena M. Cabello, Olivier Bonny, Carsten A. Wagner, Ruxandra Bachmann-Gagescu
**DOI:** [10.64898/2026.11.20.26368494](https://doi.org/10.64898/2026.11.20.26368494)

## Content

Abstract

Background

The majority of rare diseases are caused by pathogenic variants in a single gene with Mendelian inheritance. In contrast, common diseases typically have complex genetic etiology, ranging from a cumulative impact of many common genetic variants with small individual effects, to fewer rare variants with larger effects, with monogenic forms at the rare end of the spectrum. While unknown prevalence of the monogenic fraction of common diseases and incomplete penetrance make identification of such monogenic forms of common diseases particularly challenging, their diagnosis can be essential for precision medicine. Automated rare variant prioritization tools, such as Exomiser, aid whole exome sequencing-based rare genetic disease diagnostics. However, Exomiser’s utility has not been systematically assessed in the context of monogenic forms of common diseases prior to this study.

Methods

We evaluated and optimized Exomiser for prioritization of rare pathogenic variants in common disease using a large kidney stone disease (KSD) cohort (701 cases, 200 controls). First, we benchmarked Exomiser’s performance across different settings for KSD “gold standard” variants in established KSD genes with Mendelian inheritance. Next, we utilized the optimal pipeline for discovery of novel KSD genes and compared Exomiser’s findings with results from gene-level rare variant enrichment analyses in an extended in-house cohort and the UK Biobank.

Results

With the optimal approach, Exomiser ranked within the top five rankings nearly all (94%, N = 48) previously defined “gold standard” KSD gene-participant pairs from an established KSD gene panel. Using this tool, we additionally nominated 62 novel genes predominantly involved in ion homeostasis, which are now available to the scientific community as candidate genes for KSD. Out of these genes, orthogonal approaches also support ABCC6 as a strong KSD risk gene, in line with previous research, providing a proof-of-principle supporting the utility of Exomiser in the context of common disease.

Conclusions

This study serves as an example for automated variant prioritization in the context of monogenic forms of common diseases, which is a key step for precision medicine.

1

Optimizing Exomiser to prioritize candidate genes underlying 1
monogenic forms of common disease 2
Jana Petr ovs ka 1,2 , Isabel Rubio-A li aga 3 , Dorian T'Sjoen 4 , J udith Van Wyns b er ghe 4 , Oliv ier  3
Vanak ker 4 , J ohannes Münch 3 , Elena M. Cabello 1 ,  O livier B onn y 5,6,7 , Carsten A. Wagner 2,8 , 4
Ruxandra Bachmann -G age s c u 1,2,8  5
 6
Af filiations: 7
1 Instit ute of  M edic al Genetics, Univ er s it y o f Zuri ch, Schlieren- Zurich, Swi t zer la n d  8
2 D epartment o f M olec ular  L i fe Scienc es , Univ er s it y of  Z u rich, Z u rich , S wit zerland 9
3 Instit ute of  Phy siology, University of Zurich, Zurich , Swi t z er land  10
4 Ectop i c Miner aliz ation  R es earch Gro up, Cen ter for  Med ical G enet ics, G he nt  U niversity 11
Ho s pital, Ghent, Belgium    12
5 Ser v ice of Nephrology and H y per tension, La u s anne Unive r s it y H ospital and U niversity of 13
Laus anne, Lau sa n ne, S witzerland 14
6 D epartment o f Bio m edic al Scienc e s, U niver s ity of Lausanne, L au sanne, Sw i t z er land  15
7 Ser v ice of Nephrology, Fribour g State Ho s pital, Fribo urg, Switz er land  16
8 Zur ic h Kidn ey Cent er, Univ er s it y  o f Zu rich, Zuri ch, Swit z erland   17
 18
Correspondence : 19
Jana Petrovska 20
jana.petr ovs ka-david@uz h. ch  21
 22
or 23
Ruxandra Bachmann- G agescu 24
ruxandr a.bac hm ann@ m l s .uzh. ch   25
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint
NOTE: This preprint reports new research that has not been certified by peer review and should not be used to guide clinical practice.

2

Abstract 26
Background:  The majority of r are d isea se s are ca u sed by patho genic variants in a s ingle 27
gene with Mend el ian inh er itance. In c o ntrast, common  d i seases t ypically  have complex 28
genetic etiology, rangin g fro m a cumu l at iv e imp a ct  o f many c om mon genetic va r iants w it h 29
small  individual e ffects, to f ew er  rare variant s  with larger  ef fects, wi t h monogenic form s  at 30
the r are end of the s pectr um. W h i le unknown pr eval en c e of t he monogeni c fraction of  31
common diseas e s and in complete pe net rance make ident if ication of such monogenic forms 32
of common  d i sease s  part ic ular ly chall enging, their diagnosi s  c an be essential for  pr ecis ion  33
medicine. Automated ra r e v ar ian t pri or itization tools, s u c h a s Ex om is er , ai d whole exome 34
sequenci n g - bas ed r are genetic dis ea s e dia gn os t i c s. However, Exomiser’ s ut ility has  not  been 35
s ystemat ic ally asse ssed in the context of  mon ogenic form s  of commo n dis ease s  pr i o r to this  36
study.  37
Methods:  We evaluated and op timiz ed Ex om i ser fo r prio r it ization of r a r e pathogenic 38
variants in c o mmon diseas e u sing a  la rge kidney stone disease (KSD ) c oh ort (701  ca se s , 2 00 39
contr ols ). First, we benchmar k ed E xomiser’s perfo rmance ac r o ss differ ent settings for KSD  40
“gold s t a n dard” v ar iants in establishe d KSD gene s w it h Mendelian inher it a nc e. Next, we 41
utilized the opt i m a l p i p e l ine for disc over y of  novel  KSD  genes  and compar e d Ex om i ser’ s 42
findings wi t h results from gene- l evel rar e v ar iant  enrichment  anal yses in a n extended  in -43
house cohort  and  t he U K Biob a n k .  44
Results: Wi t h the opt i mal app roach, Ex o mis er  ranked within the to p five ranking s  near l y all 45
(94%, N  = 48)  previousl y def i n e d  “gold standard ”  KSD  gene- participant pai r s  fr om an 46
establis hed  K S D  gene panel. Usin g t his  t ool, w e addit ionally nom inat ed 62 novel genes  47
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

3

pred ominant ly involv ed  i n  ion  h o meo sta s is , whic h  ar e now a vailable to th e  s cientific 48
communit y as c an didate genes  fo r KS D. Out of t hes e genes , orth ogonal ap proaches  al so 49
support  ABCC6  as a str ong KSD ris k gene, in line wi th pr ev i o us  r es earch , pr ovi d i n g  a pr oof -50
of-p rinciple  s uppo rting the ut i lity of E xomis er  in the context o f comm on dis ease.  51
Conclusions: Thi s  stud y serves  a s an example for automated v ar ian t priori tization in th e 52
context of m onogenic  f orms of comm on diseas e s, whic h  i s a key step for  pr ecis ion  m edic ine.  53
 54
Key wor ds: Exomiser, mono g en i c , common diseas e, Kidn ey Sto ne D is ea se,  ABCC6  55
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

4

Introduction  56
Genomics resear ch in the last decade s  ha s greatly c o ntribut ed to nov el disea se-gene 57
disc over y in bot h rare and commo n d is ease s . M ore than 70% of  all rar e dis ease s  ar e  58
con s ider ed to have a genet ic origin wi t h Mendel ian inheritance, w h ere dis ease results from  59
mut a t ion in a s ingle gene (1). Ident ifi c at ion of the causal  gene r es pon sible for disease n ow  60
typically  r elies  on whole exome s eq uenc ing ( WES), which i d entifies a large num ber of 61
genetic variants in a n y individual. Making the cor rect diagno s i s then r el ies on pro perly  62
prior i tizing t he most likel y cau s at iv e variant , depending on in for mat ion f r o m the r apid ly  63
growing resour c e s for standar dis ed disea s e and phen otype definiti on, such  as  H uman 64
Phenot ype O nt olog y  ( HPO) (2), pop ul a t ion-l evel g en et ic var i ant  fre qu e n c y estimation 65
(GnomAD  (3)), gene- to-p heno type m apping database s  such a s  Online Mendelian 66
Inher i t ance in M an (OMIM)  (4,5) and in s ilico variant path ogenic it y pr edic t i on algorithm s  67
(e.g., AlphaM issense ( 6), Spli ceAI ( 7), CAD D (8), et c .) . To a c celerate and im pr ove this 68
pro c es s , t ools  su ch a s  Exomi s er ,  AI-M ARRV E L, D eepRare, etc., that  a ggr egat e data fr o m 69
these resource s, hav e been develope d f or rar e -varian t pr io rit ization in Mendelia n  d i seases  70
(9–11). Such to ols  enable us to syste matically and efficiently i n v estigate v ariant s  in an 71
exome-wide mann er , l o ok at  a  br oad er ph e n otypic c ont ex t  and rapidly update t he s earch to  72
incorpor ate nove l dis coveries (9,12 ,1 3).  73
In contr as t t o rare diseas e s, common diseas e s t ypica lly have a comp l ex gen etic etiology, 74
with a cumulative i mpact of many co mmon genet i c variants with a rela tive ly s m al l individual 75
effect. H owever, a s ubset of  ind i vid uals with common disea s es harbor  one or a few rar e 76
variants with intermediat e-t o -large si ze effects, with mono g en i c for ms at  the rar e en d o f the 77
disea se spe c t rum. These rarer  monogenic form s  can be phenotypicall y ind i stingui shable 78
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

5

fr om c o mmon complex f orm s , as fou nd acros s  di sea s e areas s u ch a s monogenic c an cers 79
(14), card i o v as cula r  dis ea se (15), neu r odegenerative d isorder s  su c h  a s Par kinson' s  di sea s e 80
(16) and dem entia (17), diabet es  (18) , inf la m mato r y bo w el diseas e (IB D) (19) , chr onic  kidne y 81
disea se (C KD ) (20) or  ki d ney stone dis eas e ( KS D ) (21) . Th u s, the same disease can be cau sed 82
either  by  p a t hogenic var i an ts  in a single  gene in a monogenic for m, or mo re frequ en tly by 83
the combined effects  of  multipl e low- impact variants and environmental fa ctors, whereby 84
this does not repr es ent  a clear- c ut  dic ho tomy, but r ather a spectrum . N ea r t he rare  end of  85
this s p ect rum are genet i c variants car rying strong r isk, yet still n eedi n g add i t ional g en et ic 86
and/or environmental factors to r eac h t he dis ease threshold, a si t uation oft en refe r red to  as 87
“monogenic wi t h incomplete pene t ra nce” .  88
Identif ying mo nogenic  f orms of common diseas e s poses unique challenge s . When aiming to 89
identify causative gene variant s  with M endelian i n he ritance in th e context  o f rare d iseas e s, 90
all v ar iants wit h hig h  alle le f r equency in t he popula tion can be ex cluded given the link 91
between diseas e pr ev alence and dise a se-allele fr equ enc y. H enc e, variant s  with allel e 92
fr equenci es above 1% a r e typical ly ex cl u ded in the fi rst steps of the analy si s. In contr a st, in 93
common diseas e s the disea s e pr ev alence is  high and t he fraction of mo nogenic  cau se s  is 94
typically  un k no w n , so it is un c lear  w h e r e to p lace a t hreshold for  a l lele fr eq uency c ut -off, or  95
how to pr ior itize the mor e lik ely-t o-b e-diagnosed individuals  (22, 23). Thi s  i s furt her 96
complicated by the fact th a t  monogenic form s  of commo n dis ease s  oft en have an 97
incomplete pene t rance (24,25). D es pi t e t hes e significant chall enge s, rar e var i ant  98
prior i tization in the context o f  monog enic form s  of commo n dis ease s  is a  k ey s t ep towards 99
bett er p recision medicine. Certain m o nogenic  fo rms of common diseas e s are well-100
establis hed , and  some already actionable, i.e., asso ciated with change s  to  clinical 101
management  o ptions for t he pat ient (26) . However, many mor e li kely rema in un i d enti fied. 102
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

6

In this context of commo n dis ease s , it appear s  par ticula r ly im portant  t o ap ply high 103
thr oughput  aut oma ted appr oaches  to  iden ti fy pos s ible monogenic for ms .     104
The most widely-adopted f ree, open - sour c e t ool for auto ma ted rar e  va r ian t prioritization is  105
Exomis er  (27), with pr oven util ity acros s  Men deli an diseases (28–30) . H ow ever, it has barely 106
been used in the context of comm on  dis ease s  so far; on c e in th e cont ex t  of  heredit ary 107
breast and ovarian cancer (31) and o nc e fo r ca r diomyopath i es (32). While this tool has  been  108
recently opt imiz ed fo r use in t h e c o ntext of rare dis ease s  (3 3), its  per for manc e when applied 109
for  c apt uring  monogenic for ms  of  comm on dis eases  ha s not been s ys t ematical ly  evaluated.  110
KSD r epresents a ver y good  m odel for  s y s t ematic evaluation  of Ex o mis er ’s  per formance fo r  111
identifi cation  o f monogenic form s  of comm on dis ease. KSD ha s a wor l d -wide a ver ag e 112
lifet ime preval en c e of ~10% and a high recur rence rate (34) . It is  cau s ed  b y a complex 113
inter ac t ion o f genetic, environmen t al  a n d dietary contr i b utions (35). Genome wide 114
asso ciation studies (GWAS) have found KSD -asso ciated common variant s  at dozens of loci  115
(36,37)  and  gene- lev el analys i s ha s  ident ifi ed rare va riant  bu rden in SLC34A3  as an 116
additional KSD  cont ribut o r (38), un de rlying the complex ge n etic ar c h i t ectu re of t h is  disea s e. 117
Mon ogenic  fo rms of KSD are well es t ablis hed with def ined gene pane ls  us ed in diag n os t ic  118
practice (e.g. 3 5 high evidenc e, i.e., “ green” genes  fo r nephro c alcino si s or neph roli thiasis  in 119
the Genomics  England P anelAp p, v .6.3 ( 39)). Recently, we redefined t he c li nical relevanc e of  120
genetic variants in a p a n el  of  such est ablis hed KSD  gene s , b y combining ca r efully c ur ated 121
genetic data with deep biochemical p henotyping in the lar g e Swis s  Kidney Stone Coh ort 122
(SKSC) (21) . This  integr ation of biochemical data impacted the in t erpr et ati o n of t he c linical 123
si gn i f ic an ce of genetic variants, result ing in 6.8% of adult kidney s t one form ers ( KSF) 124
carryin g stron g  KSD  risk variant s , i.e. , being at the “monogenic with incomp lete pene t rance” 125
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

7

end of t he s pectr um. Taking t hese  r e sult s  as a  “ gold standard” variant dataset pr ovi d ed us  126
with a unique opportuni t y t o es t imat e Exomis er ’s  per for manc e in t he c ont ext of a common 127
disea se and sub s equ e n tly u s e it fo r n ovel gene dis covery.  128
We h ere present an opt im iz at i o n pip eli n e wher e we f irst eva luat e d and op timized 129
Exomis er ’ s  per form anc e fo r rar e  var i a n t prioritiz at ion in a comm on dis eas e, KSD, a cro s s  130
different settings by looking at  gold st andar d v ar iants i n  established KSD ge nes. W e next 131
utilized the opt i miz ed pipelin e for  no vel gene dis covery and compared Exomiser’s finding s  132
with results fro m gene-lev el  r are  vari ant enr ic hm ent analys es whic h a ggre gat e  ( rare) 133
variants within a gene ac r oss part i cip ant s , a s  a mor e c o mmon met hod us ed  in t he c on text o f 134
novel c o mmon diseas e gene identification. Ther efore ,  t his  wor k  dem ons t rates how a tool 135
with wide-spread use for aut omat ed genet i c variant pr ior itization  in r a r e  d is ease s can be 136
optim i zed and appl ied in t he cont ex t  of monogenic form s  of a commo n d i sease.  137
 138
Methods 139
SKSC study cohort  140
We u s ed data fr om 716 adult KSF and  201 non- k idney stone fo rmers (NKSF ) from  t he SKSC, 141
a multicenter  longitudinal observatio nal study. KSF s  had either  recurr ent kidney s t ones  or  a 142
si n gl e stone occurr en c e and at  least one addit i o na l kidney stone (KS)  - formi n g  r isk factor . 143
Absence of KS was confirm e d  in t h e N K SF b y computed t omography (C T). The precis e study 144
desig n  an d furt her part i cipant  char ac t eris t ic s have been described  in m ore  detail e lsew her e 145
(21,40) .  146
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

8

WES data acquisition and preprocessing   147
DNA wa s e xt racted fro m periph er al  bl o od and W ES wa s  per form ed us ing the ID T x Gen 148
Exome Research P anel v2 (In tegrated D NA Tec hn ologies, Cor a lville, Iowa, U SA)  o n N ovaSeq 149
6000 s ystem ( Ill u mina Inc .) . Alignment and variant calling we r e done  using D RAGE N B i o -IT 150
Platfo rm V3.9 (Illum i na In c .) . The ave rage coverage wa s  2 02. Exome s w it h a coverage < 100 151
were rep ea t ed. The av er age dupl ic at e rate was  7.4, t he av er age Q30 ba se s  (h a ving ba se-152
call ing ac cura c y of  99.9%) was 9 2.72 , and the average Ti/ Tv rat io wa s 2.29. For mor e 153
infor ma tion pl ease s ee (21) .  154
Individuals  with  m i ssing demographi c  inform a tion, mismatch between self- repo rted gender  155
and WES - derived s ex infor mation, an d genet i c duplicate samples  ba sed on  a W ES kin s hip 156
analys is were excluded fr om th e stud y , r e s ult i n g  in 701 KS F and 200 NK S F r emaining f or 157
downstream  analyses.  158
Data analyses 159
The data analys is wor kflow is  dep i cte d in Figure 1. 160
Exom is er   161
We u s ed Exomiser v.14.0 .0 for aut om ated variant  prior it iz ation . This tool h as been 162
des c r ibed in detai l els ewher e ( 27,33). Briefl y, it calculates gene- l evel var iant and ph e n otype 163
s c or es  b y incorpor ating state-of -the - ar t annot a tions and  p rediction algorit h ms . Next, it 164
combines these s cores producin g a ranked lis t  of prot ein -coding variants and genes  a cros s  165
different inhe r itance m odes , per  indi vi d ual ( rank 1 = the m ost highly prior i tiz ed,  2 = se c o nd 166
highest, etc .). 167
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

9

Gene-set overr epresent ation  168
We u s ed th e R  packa ge c lu ster Profile r  (v4.20.0) (41) t o identi fy gene s et s  in which our newly 169
nominat ed KSD genes  ar e ov er repr es ent ed. G ene Ontology ( G O ) : Biologic a l Pr oc es ses gene 170
sets wer e con sidered. To r emove red undanc y fro m the re levant gene sets,  w e f i lt e red based 171
on semantic s imilarit ies  using the R pac kag e simplifyEnrichment  (42), v.2.6 .0 (cutof f = 0 .5), 172
keeping only the most repr es en tative  term s . We us ed a false di scovery rat e ( F D R)-cor rected 173
p-value cutoff  of 0.05 to determine  statistical  si gnificanc e.  174
Gene-level rare variant enrichment analyses 175
Gene-lev el analysi s wa s  per form e d  wi t h MAGMA  v .1.10  ( 43). W e applied th e “mult i =al l” 176
model which c o mbines  t he resulting gene-level p-val u e s of several bas e mod el s into an 177
aggre gate p-value, to captu re a w ider range of different genetic  ar c hit ec t ures and hav e 178
mor e e ven d istr ibution  of stat i stical power. For stat i stical power increase , we used WES 179
data fr om add itiona l in-hous e contr ols , a cquired  and  p repro c es s ed in an ident ic al manner  180
and in the same facil it y as the SKS C data. An c estr y  w as an a ly zed bas ed on  t he genetic data 181
in the ove rall sample (SKSC + addition al contr ols ) using the R pac ka g e Et hSE Q  (v.3.0.2)  ( 44) 182
in 2D spa ce. T h e m ajority of t he o v erall sample was  of  European des c en t (Suppl. Figure 1), 183
and non-Eu ropean indi viduals  wer e ex cluded fr om the gene- level  analys i s. W e als o  ex cluded 184
related  i n div idua ls (up to  second-deg r ee), bas ed on K IN G (45) v.2.3.1 robu st kin ship 185
estimator , and a f urther chec k with PLIN K (46) v.1.9 identity by de s c ent  (IBD)  anal ysi s . The 186
final s am ple u s ed in the gene- l ev el an alys is con s isted of 638 ca s es and 6 21 contr ols , with a 187
power > 0.80 fo r an odds ratio (OR) o f  1 .4 o r higher, when testing a si n g le gene (alpha = 188
0.05).  189
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

10

Ensembl Variant  Ef fect Predictor  (VEP ), v115.1 ( GRCh37 /hg1 9) wa s  u sed for  v ar ia n t 190
annot a t ion. W e r es t ricted the analysi s to genet i c variants with high or m oderate impact 191
ac c or ding to VEP , minor  all el e f r eque nc y (MA F) < 0 .02 i n  o ur sa m ple an d i n t he general 192
populat i o n (bas ed  o n t he G no mAD v4 .1 dat a b a se), and Co mbined Annot ati on Dep endent 193
Dep l et ion  (CAD D)  P HRED - like  scaled s core >= 20, pred i ct i n g  t he v ar iant t o b e in t he top 1% 194
most deleterious p ossible s ub stit utio ns i n  t he human genome.  195
The first t w o  p rincipal  comp onents fr om  t he ance str y a n al y si s  were u sed as  covariates in the 196
gene-level anal ysis . We derived biolo gical  sex es tim a t ion bas ed  o n the W E S data and used it 197
as an addit ional covariat e.  198
Furt hermor e, we u t iliz ed gene-le vel a sso ciation summary statisti c s  fr om th e UK Biobank 199
sample, provided on the A s t raZeneca  P heW AS Por tal: a public r epository o f gene-p henotype 200
asso ciations (47). We selected findings for “calculus of kidne y” , ph e n otype code 201
“41202# N 20 0#”, resulting in 3,9 80 ca s e s and 257 ,139 c o ntrols. Of note, the KS pheno type 202
here is first KS oc c u rrence, differ ing fr om t he SKSC, w h ere it is  >1 KS o ccurr en c e or  1 K S  203
occurren ce + risk fa c t or (see s e ction “Study cohor t”). W e con sidered findin g s bas ed on  t he 204
following s t atistica l mo dels : "flexdmg" , "ptv5pcnt" , "ptvraredm g" , "rared mg" , and filter ed 205
for  European ances t ry only , for compat ibili t y w it h the SKSC gene-level en ri chment analy s is.  206
ABCC6  cohort 207
Sequencing of the coding regions and  ex o n-int r on boundaries  and mult i p l e x  ligation-208
dependent  prob e ampli f i cation ( MLP A) of  t he ABCC6  gene was perfor med at the C e n ter fo r 209
Medical G enet ics G h e n t, Belgium, as  pr evi o us ly des c r ibed (48). There wer e 2 22 210
heter oz ygou s ca r rier s  of ABCC6  varia nts in total, 159 of which carried (likel y) patho g en i c 211
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

11

variants. For 96 of t he hete ro z ygou s carr iers of pathogenic variants inorganic 212
pyrop hos ph a t e (P Pi) levels  were mea sured as previousl y d escribed (49) . Among the 159 213
carrier s  with pat hogenic  variant s , 14 0  under went ult r as ono g r aphy and me dical  r ec o rds 214
were reviewed for  s ystematic questioning regar ding a histor y  o f nephrolit h ias is . A 215
composite renal calc ification ou tcome was  sub s eq uently defined as  t he presence o f either 216
sonographi cally det ec t ed renal calc ifications, a c linical his t ory  of nephr olit hiasi s , or bot h. 217
Statistical anal ysi s  wa s p erfor med in G r aphPad Prism (version 10.6 .1). For addit ional details  218
on the m e thodology for  the ABCC6  c oho rt see s upp l em entary mat e r ial.  219
 220
Results 221
Benchmarking and curation  222
As a first step, we inv estigated t o what extent Exomiser pri or it izes  th e r are variants in 223
establis hed  K S D  genes  ident i f ied i n  our previous work thr ough manual pat ho g en i city 224
classific at ion us in g th e A merican Coll ege of Medical G enet ic s and G en omics/Asso ciation for  225
Molecular Pat hology (ACM G/AMP)  c r iteria by an ex p e r t clin ic ian combined with  d eep 226
biochemical p henotyping (21). The se va r iants s er v ed as our “gold s t andard” for  227
benchmarking Exomiser perf ormance in the context o f  kidney stones , s er v ing a s a model for 228
common diseas e s. O f  note, among th es e gold standard variant s , some variants were 229
deemed as c au sing “ m onogeni c K S D ” or  as  r epresenting a “ str ong ri sk  fa ctor ” f or KSD in our  230
previous work based on c om pelli n g  biochemical evidenc e even when not  a ligned with t he 231
mode of  inh eri tance previously report ed in O M IM. H enc e, het erozy g o us  p ath ogenic  or  li kely 232
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

12

patho g en i c variants were deemed (partially) ca u s al in s o me ge n e s  su c h as SLC34A3 des pit e 233
being lis t ed i n  OM IM only with rece ssive inher itance.  234
Takin g ad v ant ag e of  this h i ghly curated  set of  go l d  standar d va r iants, we a pplied Exomiser 235
on the WES data of the SKSC t o tes t  and optimize i ts p erfor mance f or th i s c ommon diseas e. 236
For each variant in each indiv idu a l, Ex omiser pr ov ides a phenot ype score (depen ding o n the 237
phenot ypes  of int erest indica t ed fo r  that individua l) and a va riant sc o re (pred i ct i n g  t he 238
deleterious nes s of the variant ) . Thes e  s c or es  r ange from 0 t o 1 an d a r e c o mbined to create a 239
si n gl e gene s c o re, with higher s c o res cont ributing t o higher pr ior i tization r anking.  W e 240
initial ly ex ecut e d  Exomiser v.14.0. 0 w ith defaul t  s et tings  and “nephr olithia s i s” (ki d ney 241
stones) (HP :00 00787) a s  t he phenotype of interest. Variant s  not  pas sin g s t andard quality  242
contr ol w er e dis r ega r ded. We con sid ered genes wi t h a phenotype s c o re > 0.2 and a v ar ia n t 243
s c or e > 0.8 to be of in ter es t . The v ar i ant s cor e c onsider s the minor  al lel e f r equency (MA F) i n  244
the gener al  po pula tion ( t he hig h es t M AF fro m multi ple ances t ries t aken i n to acc oun t), and 245
exc lud es  variants with MA F  abo v e a p r edefined  thr es hold. It  al so includes  a lgor i t hms for in 246
si lico variant pat hogenic it y p rediction, incorpor ating the most severe predi ction  in t he 247
variant score, when multiple algori t h ms a r e c o n s ider ed. The population MAF threshold, th e 248
patho g en i city pr edic t ion al gor ithms used, as well a s oth e r  metr ic s, c an  b e  m odifi ed by the 249
user.  250
For SKSC individuals  with  a gold standard  var i ant  in  an es t a b l ished KSD gen e, we looked at 251
the Exomiser ranking of t he respec t iv e gene based on its phenotype and variant  scoring. As 252
part  of th e varian t -le v el scoring, we u s ed t he following a lgor ithms for in sili c o  var i ant  253
patho g en i city pr edic t ion: MVP , R E VE L , A lphaMiss en se, and Splic eA I, a s re c ommended  b y  a 254
previous optimizati on study for  rare diseas e s (33). The M AF c u toff fo r dis regarding variants 255
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

13

which are too common  in t he genera l  population  t o be o f int er es t  remaine d at t he de fault 256
setting of 2% for  c om pound heter ozygous models and was raised from  0.1% t o 1% for 257
autosomal dominant  and recessive - homozyg o us  alter native mode ls. Th e exact prevalence 258
of mon ogenic  KSD  i n  t he general pop ulation remains u nc er tain. However, we con sidered 1% 259
as an appr oximate es t imate, consi d ering KSD general populat i on preval ence of ~ 10% ( 34) 260
and ~ 10% of KSD t o be monogenic. Th e lat te r estimat e is based on our pr ev ious stud y with 261
6.7% of the SKSC ident ified as  mono g en i c (21) , allowing for  s ome addit iona l mis sed cases.  262
Furt hermor e, v ariants  ranking  top 1 in > 10% of the SKSC sample w er e dis r egarded, given 263
the high false posi t iv e likelih ood. Ever yt hing r ankin g b el o w  t hem was  r a n k e d up  +1 t o 264
compensate.  265
We estimat ed the per f ormance of ea ch Exomi s er  run by calculating t he propor tion of gold 266
standard variant s  in establis h ed g en es (21), u sing in creas in g r ank  t hreshol ds f rom 1 to  30 . 267
We d i d  n ot cons ider  v ar iants w it h rank above 30 s in ce this w a s addin g too much noise to 268
the r es ult s , in line with Exomis er  opt i mization r es earch in rar e dis eases  (3 3 ) . The v ar ia n t 269
prior i tization was  con sidered to be suc c es sful if the pr e v iously es t ablished gene wa s  270
prior i tized by Exomiser in th e same individual, regardless  of  the s p ec ific var iant and mod e of 271
inherit anc e (M OI), i.e., gene-lev el suc c e s s .  272
In our  initial  analysis, th e  pr evious ly identif i ed  gold standar d va r iant was  ident ifi ed by 273
Exomis er  within the to p 30 rankings  in 63 % ( N  = 32) of c arrier s . To opt i m iz e Exomiser’s 274
perf ormance, we s uc ce ssively r e-ran th e analy se s  with t he following s ett in g al t erations: 275
1)  Expanding the lis t  of phenot yp e s 276
Mult iple phenotypes (HPO codes) c an  be pr ovi d ed to Exomis er  for t he s ame individua l and 277
bro a d ening t he s ear c h  b y extend i n g  t he phenoty pe list c an  b e  ben efic ial in certain ca s es . 278
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

14

Theref ore, an expert  nep hrol ogist provided a lis t  of ter ms  biologically linked t o 279
nephr oli thias is (e.g. , hyper calci u ria, h ypoc it ratur ia, etc.) whic h wer e t hen mapped ont o HPO 280
codes ( S u ppl. Ta b l e 2) ,  N  = 31. W hen  m ultip le HPO codes  wer e available, t he most gener a l 281
one was  selected.  282
2)  Disregar ding t he mode of inhe r itance  283
Exomis er  us e s OMIM inher itance mode information by checking if a patien t ' s candidate 284
genotype is c on sistent with t he reported disea se inherit anc e pat tern and h alves the 285
phenot ype score in cas e of  incon si s t ency. As previously mentioned, t he mo de of inhe r itance 286
for  our “gold s t a n dard” v ar iants did n ot always align w it h what is  r eported  i n  OM IM for  t he 287
respective es t abli shed gene. This i s d ue to th e “gold standard ”  ut i lizing an additional level  of  288
infor ma tion -  blood  an d u rine bi ochemistry data. For  example, SLC34A3 is listed only under  289
autosomal reces s ive inherit a n c e in OMIM , w h i le it was identified as aut osomal dominan t in 290
our  “gold standard ”  list and c o nfirme d by ot her cohort s  (5 0,51). G iven the very r ec ent  291
publication of t his  list, it has n ot yet been incorpor ated in OMIM . Th erefor e, we r eran 292
Exomis er  dis r egarding the OMIM  i n heritance mode contr ibu tion t o the sc or ing.  293
As indica t ed above, w h e n  focus in g on th e f i rst 30 ranked gene s p er part i cipant  and  selecting 294
“nephrolit h ias is”  a s the only phenoty pe Exomiser found  t he pr eviously est ablished variants 295
in 63% (N  = 32)  of c a se s .  When focu sing only o n the first one or  the fi r s t f i v e to p-ranked 296
genes wit h default values , we identifi ed  59 %  ( N  = 30) , and 63% ( N  = 3 2) c ar riers, respectively 297
(Figure 2A ). W ith  t he op timized pipe li ne, extending the phen o type lis t  a n d dis r eg ar ding 298
inherit anc e mo de, 94% ( N  = 48) of  t h e va r iants were ident ified  within t he t op 5 r a n k s . 299
Including va r iants furt her down the l i st did not  s ubstant ia lly impr ov e per fo r manc e beyond  300
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

15

rank 5. Only 1  add i t ional c ar rier was iden tifi ed when extend ing to r ank <= 30, r eac h i n g  a 301
tot al of 96% (49 out of 51 carr iers pri orit iz ed).  302
The two unident if ied gene-par t ic ipant  pairings  wer e f or the genes SLC4A1 and SLC34A3, 303
respectively. In  t he case of SLC4A1, this wa s  due to  t he va r iant (c.713A>T)  h a ving a G n omAD  304
MA F slightly above the set thr es hold. The mis s ed  var i ant  in SLC34A3 (c .1 058G >T) wa s 305
filte r ed out due t o a va r i ant  s cor e o f 0.76. G iven that  t his  was the only “ go ld standar d”  306
variant with va riant  s core below our  s et  t hreshold of  0.8 (Figur e 2 B), we dec ided no t to 307
lower th e threshold to avo id int r oducing nois e when extending t o novel  ge nes.  308
As all  gold standar d v ar iants had a  ph enotype scor e > 0. 5 ( Fi gur e 2B), we deci d ed to 309
increase o ur initially s et t hreshold of 0.2 to  0 .5 f or this metr ic . The major it y of the gold 310
standard variant s  were as s igned a s var iants of unknown s ignifican ce (VU S) by the 311
autom ated Exomis er  as signment (Fig ure 2C ), indic at ing t hat the addition o f cli n i cal data (in 312
this case biochemical  dat a releva n t fo r  t he analyzed genes) improves va r iant classific at ion as  313
expected.  314
Nominating candidate novel kidney stone genes 315
Aft e r having us ed  t he previous gold s tand a r d dataset to optimiz e Exomiser in this context 316
and ensuring that  i t  s uc ce ssfully prioritiz es the major ity of manua lly found established KSD 317
genes wit h c linically r elev ant  v ar ia n ts , w e next mo v ed t owards nominat ing novel candidate 318
genes f or mono g en i c for ms o f KSD a mong genes not a ssociated with KSD yet.  Co ns i d e ri n g  319
our  lar ge sample siz e, we fo cused onl y on  var i ant s  with r ank 1, for noise reduction.  320
We u s ed th e f ollowi n g  f i ltering criter i a  when evaluating put ativ e nove l  KSD  genes : a) 321
Var i ant s  with i n  a gene must be pr es ent  i n  at  l ea st t wo c a ses.; b)  A  v ar iant can be present in 322
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

16

no mor e than 1% of  cas e s or contr ols . ; c) The odd s rat i o  f or a giv en  gene is > 0.25 (to 323
rem ov e genes where the od ds  of carr ying a variant  wit hin that gene are substantially higher 324
in contro ls  than in cases: this filter i n g step r emoves  obvious negatives  bu t keeps  genes w it h, 325
e.g., 1 c ar rier in cas e s and 1 in c o ntrols to avoid being too str i n g en t, as  con tr ols  may have a 326
relevant va riant  w i t h inc o mplete  pen et rance a n d/ or  dev elop  a KS late r  in l i f e).; d) The 327
variant carr ier was  filte r ed out if t he i ndivi d ual  was al so a carrier  o f a gold standar d va r iant 328
in an es t ablis hed KSD  g en e ( i.e. alr eady had  a mo nogenic  cau se  ident ified ) ; e) The variant  329
should not be classified as  ( l ikely) benign by E xomis er ’ s  aut omated ACM G  c rit er ia 330
assignment .  331
Us ing thi s optimized pipelin e, we i d e ntified  62 genes as novel c and i d a t es  f o r KSD. A list of all 332
identifi ed  genes can be found in Suppl. Table 3, and more det ai led in f orma t i o n regarding 333
the variant s  identi f i ed ( N total  = 176: 159 VUS; 1 6 L P;  1 P, a s a ssigned b y Exo miser) and  t heir 334
carrier s  (including urine and bloo d bi oc h emis t ry) is  available per gene from our onl ine 335
bro w ser: h ttps://s ks c-variant-and -b io chemis t ry. shin y ap p s .io/ex o mis er -can didates / . Based 336
on gene-set overr epresentat ion  analysi s , we found  t hes e gene s to be pr ed ominantly 337
involved i n  purine nucleo tide m et abo lic  pr ocess ( GO:00 06163)  and  in m onoatomic cation 338
homeostasi s  (G O:0 05508 0) (Figure 3 A ). 49 of the 62 genes nominated by Exomiser already 339
have an O M IM-r ec o rded disease asso ciation while 13 hav e no t yet been d e s c r ibed as  340
monogenic disease gene s .  Among the 49 candidate genes known to be asso ciated with 341
other  non -KSD  dis ea ses, we identifie d  ATP7B, FGF23, GNA11  and PHEX, w hic h have already 342
been ass o ciated to  some extent  w it h KSD and are already included in some, but not  a ll, KSD  343
genetic testing panels  ( 52). FGF23  an d GNA11  f or example are als o include d in the 344
Genomics En gland PanelApp fo r neph r oc alcinosis or nep hrolithiasis  as c and idat e “ r ed”  345
genes , i.e., gene s wi t h low l evel of evi dence - support ed by a  sin gle s our c e or  only 346
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

17

prelim inar y data (v6.3; htt ps :// p a n el a pp .g en omicsengland. co.uk / panels/14 9/ (39)) . 347
Similarly, ATP7B  or  CFTR  cause di s t inct  dis or ders (W ilson disease and c ystic  fibrosis 348
respectively), where s o me ev idence o f as s ociation with  kidney stones ha s  b een pr ev iou s ly 349
repo rted (5 3,54) . Thi s  support s  t he utility of our approach, as  th ese gene s, while clearly 350
asso ciated with oth er  monogenic conditions, appear to  also be invol ved i n  K S D , prob a b l y 351
thr ough se cond a r y effects su ch a s  dy sregulation of  calcium and phosphate met a b ol is m by 352
PHEX, GNA11  or FGF23  m utations.   353
Two of the newly nominat ed g en es , namely MUC2  and MUC20 , are on Exo miser’s bla c k li s t  354
due to having a high number  of va r ia nts c alled in healthy individuals . Since  havi n g  a kidney 355
stone is  no t a typica l ex clus ion crit eri um when recr uiting healthy c o ntrol p ar ticipants i n  356
most studies and s ince ther e i s already s o me ev idence for  the  involv ement of  ano ther mu c in 357
gene  (MUC1) in KSD  ( 55,5 6), we dec i ded no t to excl u de these genes fr om the nomina t ed 358
lis t . 359
To fur ther expl or e t h e plaus ibili t y of  an  as so c iation  b etween KSD and the candidate genes 360
nominat ed by Exomiser, we next inve s t igated if we c ou l d  iden tify s om e o f t hese novel 361
nominat ed ge n es  th rough other  met ho ds .  362
Comparing Exomiser-nominated genes with gene-level rare 363
variant enrichment   364
As an orth ogonal a p proach for identif ication of nove l candidate genes  f or monogenic KSD, 365
we perfor med  a gene-leve l rare varia nt  enrichment analysi s to ident ify KSD-candidate genes 366
in the SKSC. To impr ov e stat i stical power, we increased the number  of contro l  samples by 367
including WES data fr om in-house contro l s sequenced i n  t he s ame m a n ner ( N  = 621). 368
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

18

Unfort unate ly, no gene reached geno me-wide sig n i f ic ance for  KS  a s s o c iation  in t he gene-369
level analysis  (Supp l . Fi gure 2) , which is n ot s u rprising giv en t he li m i ted sa m ple s ize. 370
Ho w ever , 2  o ut o f th e  62 newly nomi nat ed genes  th rough Exomiser reach ed nominal 371
si gn i f ic an ce in this ge n e-lev el r a r e va r iant enr i chmen t ana lys i s ( p  < 0.05): NCF1 and ABCC6  372
(Suppl. Table 4 and Suppl. Figure 3). Bot h of th ese are known disease gene s, wher e b i-all e lic 373
patho g en i c variants in NCF1  cau se ch r onic  gr anulomatosis  disea s e while bi-allel ic  374
patho g en i c variants in ABCC6  ar e respons ible fo r pseudoxanthoma elasticum. Both 375
disorder s  are inher ited in a reces sive m anner. In pseudoxanthom a  elasticum, ABCC6  376
dys f unction leads  t o reduced ATP t ransport and decr ea sed levels  of t he c ir c u l at ing 377
calc ification inhibit or PPi, which i n  t urn cau ses  abnor mal tissue calcifications incl u ding 378
for mat ion of kidney stones in s ome p at ients ( 57). 379
In an independent  a p pr oach, we al so utilized the UK Bi obank data for  g en e -lev el  enr ic hm ent 380
in individua ls  with KS. Thi s i d entified 6 of th e Exomiser- nom inated genes that r eac hed 381
nominal signific ance ( p  < 0.05) (Supp l . Table 4), amo ng w hi ch we found ag ain ABCC6 . An 382
overview of  the ov er l ap of nomina te d genes that  wer e found by the gene- level appro a ches 383
(at least on a nomina l leve l) is  pr ovi ded i n  Figur e 3B. O f  n ote, ABCC6  was the only gene 384
si gn i f ic ant l y a s s o ciated with KS in bot h the SKSC and the UK Biobank s ample (SKSC: p  = 385
0.007; U K Biobank: p  = 0.0005). W e t herefor e  focuse d  o n this gene f or fur t her explor a tion.  386
We n ex t  m anuall y cla s sified all rare ( M AF < 0.01), exonic ABCC6  variants in the SKSC 387
ac c or ding to the A CMG c r iteria.  80 individuals  had an ABCC6  variant, o f which 31 harbo red 388
one likely pat hogenic/ path ogenic  (L P /P) va r iant, 10 a lik ely  benign/benign (LB/ B)  and 41 a 389
variant of  unknown s i gnificance ( VUS ). A ll  but one i ndividual  were het er oz ygou s for t he L P/P 390
ABCC6  v ar ia n ts .  Two individuals had two va r iants eac h, t he first carryin g a P and a VU S 391
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

19

variant, and t he s econd carr yin g a VU S a n d a  B  var i ant  (whereby  the ph a se cannot be 392
establis hed  h e r e bas ed on  W ES data alone). There wer e 10 un i q ue L P/P variants, repor ted in 393
Table 1. Import antly, LP/ P variant s in ABCC6  wer e s ignificantly mor e  pr eval ent in KSF t han in 394
CT-confir med NK S F ( OR = 8.9, p  = 0.0 07). Two out of  the ten va riant s  of in terest were ranked 395
top 1 by Exomiser. All ABCC6  v ar ia nts, including VUS and L B / B variant s  are r eported  i n  396
Suppl. Table 6.  397
For LP/P ABCC6  variants with M AF > 0. 001 w e addit ionall y che cked for a variant-l evel kidney 398
stone asso ciation in the UK Biobank. This ident ified two suc h  var i ant s , bo th with si gnif i cant  399
kidney s t one asso ci at ion (N M _00117 1.6: c.342 1C>T: OR = 2.0 1, p  = 0.0 00 6 ; NM _00 1171. 6: 400
c.11 71A>G: O R = 1.42 , p  = 0.002), Sup pl. Table 7.  401
We n ex t  analyzed the clinic al and biochemical data in a coho rt of indi vidua ls wi t h 402
h e t e ro z yg o us  L P/ P  ABCC6  va r iants ( N =159)  from Be lgium. 15. 72%  ( 25/159)  of  i n div iduals 403
had renal calc if i cation s  and/or clinic al  episode(s) of lithiasis . Since the preci se  pr eval en c e of 404
KSD and of  renal c alcifications i s un kn own in this population, i t  rema ins unclear  w het her t his  405
repr es ent s  a si gnific ant ly increa sed incidenc e. A naly si s  of  the plas m a P Pi levels in 406
h e t e ro z yg o us  L P/ P  ABCC6  va r iant carrier s  did not  s how a sig n i f ic ant  differe nce between 407
individuals  with or  wi thout a histor y of  k idn ey stone s (Suppl. Figure S4). D e spite t his , th e 408
genetic asso ciation between LP/ P ABCC6  variants identified  t hrough our  E x o mis er  a p proach 409
is  suppor ted by the gene-level rar e va r i an t enr ichment  analysi s  in the SKSC and in UK 410
biobank, by the variant- lev e l ass o ciation in th e UK biobank and by previous litera t ure 411
(57,58) .  412
 413
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

20

Discussion 414
This stud y show s  ho w  a widely  u s ed t ool for variant  prior it iz ation  dev eloped for rar e  415
disea se s can be u sed for identifying monogenic forms of a common, complex disea se. The 416
avail abili t y of  a large and caref ull y  curat ed datase t , where genetic variant i nter pre t ation is  417
support ed by bioc hem ic al data, r epresents a n  ideal setting fo r benchmarki ng Exomis er  in 418
the cont ex t  o f a com mon d is ease. Aft er opti m iz ing the sett i n g s for  our purpos e by extending 419
the phen otypic list and disregarding p r ev iou s ly assi gned inheritance modes, 94% of the 420
“gold s t a n dard” gene-part i cipant pairings  were pr iori tized by Ex o mis er  w it hin the top 5 421
ranking s, indic at ing good  p erfor mance. Since inclu s ion of  var i ant s  r anked below  5 did no t 422
sub s t antially incr e ase the per form a n c e, r ank  5 may  be an opt i m al  cut off in the context of  423
(th i s) common  d i sease, wher e c ar efully bal an c ing the signal-to- nois e r a t io i s  par ticula r ly 424
impor tan t due t o the expectation  th a t the majority of partic ipant s  are no t affected by 425
monogenic for ms  of  the dis ease.    426
We f urth er exte nded th i s pipel ine to ut il ize Exomis er  for no vel gene disc over y and 427
nominat ed 62 g en es  not  p revious ly c onsi d ered cau s ative for  m onogenic K SD as p otentially 428
relevant f or kidney s t ones . Int erestin gly,  several of th es e genes hav e already been 429
tent ativ ely as s o c iated  wit h KS D  (52), serving a s  a positive c on trol for  ou r a ppr oach a n d 430
indicating that we can s u c ce ssfully identify relevan t signals  b y “ c a sting a w ider net”.  This  is 431
fur ther suppor ted  by the or thogonal appr oac h  r elyi n g  on  gene- lev el enr i ch m e n t analys is i n  432
the SKSC and th e UK Biobank, which both identifi ed the adenosine t ripho s phat e (ATP) 433
binding ca ssette subfamily C member 6 ( ABCC6 ) as  as s o ciated with KSD . ABCC6 is a  434
tr ans mem brane pr ot ein pred o minant ly expres s ed in the liver  and t he k idney  ( 59). 435
Mu tations in this gene ar e linked t o l ow levels of plas ma PPi, an inhibit or of calc ium  436
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

21

crystalli zation, and have been as s ocia ted with t w o  r a re diseas es : generalized ar teria l 437
calc ification of  inf anc y ( GACI)  ( 60) and pseudoxanthoma elasticum (PX E) (61) . PX E i s an 438
autosomal reces s ive multisys t em rare genet i c disorder  c har ac t erized b y  elastic fiber 439
calc ification in th e skin, the cardiova s c ular  s ys t em, and the ey es , and  h as als o  b e en  440
previously asso c iat ed w it h an inc r eased KSD  risk (57,62–6 4) . Heter oz ygou s  ABCC6  m utat ions 441
have al so been r eport ed  in indi vidual s with recurr ent KSD  ( 58) and linked to kidney sto ne 442
occurren ce as p art of a large populat i on c o py nu mber variation analy sis  (65 ) . Theref ore, th is 443
gene is  indeed con sidered as a str ong  c and i d a t e risk  f acto r for  K S D  and pri or itiz ing it by an 444
exome-wide aut om ated s ear c h  m ay be seen as  a pr oof of pr i n c iple fo r  uti l iza t ion of th is 445
meth odol ogy for ident i fic at ion of gen es  linked to  m onogenic f orms of common diseas e s. 446
The lack of significant a ssociation between plasma PPi lev els and hi s t ory of kidney s t ones in 447
an independent  c oho rt of  h e terozygo us ABCC6  carrier s  r eported  in t his  study does not 448
exc lud e an ef fec t  for he t erozygou s  LP / P  ABCC6  variants acting a s  r isk fa ctors for  K S D . The 449
small  nu mber of individua ls li m its stat i stical power and it r ema ins  uncer tain how much a 450
si n gl e plasma PPi meas u rement  is repr es ent ative of tiss ue-r eleva n t l ev els, e.g., urine or  451
kidney lev els. G iven the converging g enetic evidenc e f or ABCC6  i n v ol veme n t in KSD thr ough 452
Exomis er , rare variant  enr ichment an alyses  in the SKS C cohort  and the UK Biobank, as  well 453
as p revious  r eport s , it appear s  likely t hat LP/ P variant s  in this gene repr es e nt  a str ong ris k 454
factor , a n d pla ce ABCC6 -associated K SD t owards the “monogenic w it h inc o m plete 455
penetr ance”  end of  t h e dis ease s pect r um. 456
 This  study illustrat es  the po tential ut i lity of  aut oma ted varian t  pri or i tiz at i on for t he 457
inves t iga t ion of mon o g en i c for ms o f c om mon disea ses . This appro a ch can now als o be 458
applied to ident i fy monogenic forms of ot her  common diseas e s in large co horts, where its 459
perf ormance should be tested. Indee d, some limitati on s  must be t a ken int o ac count , as i s  460
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

22

the case wit h a ll auto mated approac hes but par ticularly in the context of comm on dis ease s . 461
As with a lot of gene tic data, a good g old standard dat as et  f or benchmar k ing is hard to 462
obtain, since i t  is  oft en diff icult to pro ve the patho g en i city of genet ic  varian t s  withou t 463
function a l studies. In this s t udy, we c ould take advantage of deep phen o ty pic  inf ormati o n 464
including bioc h emic al data t o s uppo rt our  inte rpr eta tion  of the e ffect s  of v ariant s  (21) . 465
Generating a reliable gold s t andard d at a set fo r benchmarking can however  repr es ent  a 466
challenge in ot her disorder s  where bi o c hem i cal data are not  av ailab le or a s relevant. 467
Applying the Exomiser settings defined here with ou t disorder -s p ec ific benc hmarking may be 468
of value bu t would r equ ire some positive cont rols i n  t he da taset to evalua t e t he o v er a ll 469
perf ormance.  A major  c hallenge in th is context is  t he uncertaint y abou t the actual 470
pro porti o n of m onogenic case s in variou s  common diseas e s, whi c h  d i r ectly inf luence s the 471
MA F cut -offs for Exomiser. This is  al so  linked to  t he  fact that  incom ple te p enetr anc e is 472
fr equent in monogenic cas e s of com mon diseas e s and that diseas e m ay manifest later  in 473
life. Consequently, contr ols  may carr y  stro ng d i sea se r isk alleles . In th i s ca se, we es t imated 474
based on previous w o rk that appr oxi m ately 10% o f KSD may be of or close  to monogenic 475
natur e wi t h a s t rong risk fac t or in one gene. Since t he overall preva lence of  KSD is a r ound 476
10%, this all o w ed u s to det ermin e a MA F cut -off o f  1%  ( 10%  of  10%). Thi s  would certainly 477
need to be adapted to each dis or der gr oup bas ed on  cur rent disea s e pr eva lence data. 478
One li m itati on of our study is  t hat the major ity of par t i cipant s  in the SKSC were of  Eur opean 479
ance s t ry. Therefor e, how these findin g s  t ransla t e to oth e r  ances tr ies  r emai ns  t o be 480
s ystemat ic ally inves t i gat ed i n  f utur e stud i es. Mo reover, her e  we on ly focus ed on coding 481
variants usi n g  WE S. W hole genome s equencing (WGS) and utilizing Genomiser (a variant  482
prior i tization to ol including non-codi ng r egi o ns ) ha s been s u ggested a s a  s econd s t ep for 483
WES- undiagnos ed individuals in rare diseas e s (33). Giv en t he difficulty in i nterp re ting the 484
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

23

si gn i f ic an ce of non- c oding variant s  even in rare m onogenic d i sease s, this m ay prove to be 485
even more challenging in the context  of r are m onogenic for ms o f c om mon disea se , where 486
the pr opor t ion o f expected monogeni c ca s es is un clear. Finally, while the use of Exomiser is  487
well-es t ablis hed in t he cont ex t  of Me n del ian diseas es , it is n ot the only tool  available. The 488
choice f or rar e v ar ia n t p rioritiza t ion s of tware is r apidly g r owing (10,11 ,66– 68), and it 489
rem a ins to be seen how the performa n c e of ot her aut o mated t o ols  will c om pare in th e 490
context of KSD  and other  com mon di s ea se s .  491
In summary, we s ystemat i cally  inv esti gated t he us e of  aut omated  variant  p rior i t iz at i o n w it h   492
Exomis er  in a lar ge K S D  cohort , a s an ex am ple  f or  a common diseas e with mo nogenic  fo rms. 493
Wi t h the opt i mal app roach, Ex o mis er  ranked within the top fiv e r ankings  n ear l y all 494
previously defined “g o l d  stand a r d” KS D  gene-part ic ipant  pairs f rom an est ablished KSD gene 495
panel. U sing this tool, we additionally nominated nov el genes whic h ar e now available to 496
the scientific c om munity for  furt he r i nves t iga t ion ( h t t p s: // s k s c- va r i an t - a n d-497
biochemistry. shinyapp s.io/exomis er -candidates/ ). U s in g or thogonal appr o ac h es, we pre sent 498
ABCC6  a s an example of a s t rong KSD candidate gene, also i n  line with pr evi ous  r es ear ch. 499
Theref ore, this s t udy ma y s erve a s a n  example of au t omate d variant  prior itiz at i o n i n  t he 500
context of m onogenic  f orms of comm on diseas e s whi c h  is a key step for  precis ion  m edic ine, 501
given i t s  po tential ly high c linical utilit y. In the ca s e of  KS D , we c ould pr evious ly show that 502
having a r are genetic variant with a st ron g  imp a ct  in KSD -related  genes is  pr edictive o f 503
kidney s t one recurr enc e (2 1) whic h may impact th e clinical m anag em ent of affected  504
individuals .  With this s t udy, we t ake a step fur ther  toward th e succe ssful diagnos i s of 505
monogenic for ms  of  c om mon dis ease s, wit h potentia l impact on diseas e pr ognosis and 506
tr eatmen t .   507
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

24

Tabl e 1. LP/P ABCC6  variants in SKSC 508
V a ria nt  ID  AC MG  H GVSc  HGV S p Consequence EXON  INTRON GT gnomADe
MA F
CA DD  MA C
Case
MA C
Contro l
Ex o m i s e r
Ra nk
HI GH IM PACT
1 6 :16 2 5 6935:G: A  P  NM _ 0 011 7 1 . 6 :
c.34 2 1 C > T
NP_00116 2 . 5:
p. (Arg 1141Ter )
stop g ain ed  2 4/ 3 1  - 0 / 1 1 . 7 e -0 3 4 1 . 0 4 0 1 1
1 6 : 1 6 2485 1 0 :A C :A LP N M_001171.6 :
c.4182 d e l
N P_ 00 1 16 2. 5 :
p. (Ly s1 3 94 As nf s Ter9 )
fram e shift 2 9/ 3 1  - 0 /1  3 . 2e-05 2 7 .3 1 0 5
2
1 6 : 1 6 3082 3 4 :G:G C  LP N M_001171.6 :
c.546d u p
N P_ 00 1 16 2. 5 :
p. (Le u18 3 AlafsTe r1 3)
fram e shift 5/31  - 0 /1  1 . 3e-05 2 4 .6 1 0 2 3
1 6 : 1 6 2516 6 7 :C:T P  N M_001171.6 :
c.3736-1G>A
- spli c e
a cceptor
- 26/ 3 0  0 /1  1 . 6e-05 3 5 .0 1 0 3 4
MO D E RA T E  I M PA C T
1 6 :16 2 7 2807: C :T  LP NM _ 0 011 7 1 . 6 :
c.22 6 3 G>A
NP_00116 2 . 5:
p. (G ly7 5 5Arg)
miss e ns e 1 8/ 3 1  - 1 / 1 2 . 1 e -0 5 2 7 . 1 2 0 1 1
1 6 : 1 6 2958 6 3 :T:C LP N M_001171.6 :
c.1171A > G
N P_ 00 1 16 2. 5 :
p. (Arg391 Gly)
misse ns e  9/31  - 0 /1  7 . 0e-03 2 1 .0 17 1 142
1 6 : 1 6 2827 6 4 :A:G  P  N M_001171.6 :
c.1703T> C
N P_ 00 1 16 2. 5 :
p .( P he 56 8S e r )
m i s s e n se 13 / 31  -  0/ 1  4. 7 e - 0 5  28 . 3  2  0  23
1 6 : 1 6 2487 5 5 :C:T P  N M_001171.6 :
c.4016G>A
N P_ 00 1 16 2. 5 :
p. (Arg133 9 His)
m i s s e n se 28 / 31  -  0/ 1  1. 9 e - 0 5  29 . 3  1  0  2
5
1 6 : 1 6 2488 7 9 :C:T LP N M_001171.6 :
c.3892G>A
N P_ 00 1 16 2. 5 :
p. ( Val129 8 I l e)
m i s s e n se 28 / 31  -  0/ 1  2. 6 e - 0 4  27 . 2  1  0  78
1 6 : 1 6 2488 3 1 :G:A  P  N M_001171.6 :
c.3940C > T
N P_ 00 1 16 2. 5 :
p. (Arg131 4 T rp)
m i s s e n se 28 / 31  -  0/ 1  7. 9 e - 0 5  26 . 2  1  0  2 6


 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

25

 509
Figure legends 510
Fig. 1 Workflow  511
An over v iew of the data analyses w or kflow. The input (SKSC WE S  dat a a n d a  ph enoty pic l ist)  512
is  dep i ct ed i n  light  b l u e; Ex om i ser- re l ated steps are depicted in dark blue. The additional 513
appro a ch, i.e.  gene-level rare va riant e n richment analysi s in-house (S KSC +  additional 514
contr ols ) and in t he U K Biobank is depic t ed in green. Creat ed in B ioRende r. Petrovska , J . 515
(2026)  h ttps:// BioRend er.com/c6mzu 2h   516
Abbr evia t ions: W ES , W h ole  Exome Se quencing; S KS C, S w is s K i d ne y Sto ne C ohort ; KS, K i d ney  517
Stone; H PO, H uman Pheno type O nt ology.  518
 519
Fig. 2 Benchmar king Exomiser in the context of kidney stone disease  520
1 Varian t s ranke d 1 by Exomi s e r fo r at le a s t o ne  par ticipa n t are p re sen ted in bold. The fi rst vari an t  (c .3421C > T
p.(A rg11 41Ter) wa s  rank ed #1 in 1 pa rtic ipant an d ra nked #2, #3 and #5  in t he ot her 3 carri er s  (S uppl. T abl e 6 ).
2 SLC34A1, SLC13A1, CD8A, PEX10 ranke d  above . Of note , th e top -r anking  gene  SLC34A1  is an e stabli s he d  KSD ge ne
c ausing di s ea se i n a rec essive  mod e a nd the par tic ul ar va r i a nt  in (c.3 98C >T p .(Ala 133Val)  i s  a r ecurr ent va r i a nt with
MAF of 0 .4% in GnomA D  and c onf licting  i nterp re tati on s  in Clinv ar and wa s th us  n ot  con sider ed c au sal  ( s ee S uppl .
Ta ble 1).
3 HOGA1  rank ed a bov e.  O f no te, t hi s is a n e stabli s he d  KSD ge ne ca u s in g di se a se i n a  rece s sive mo de, wh il e thi s
in dividua l had only on e he ter oz y gous va ria nt  (c.700 + 5G> T) in thi s ge n e ( s e e Suppl . Tabl e 1) .
4 MYH1  and  MT-NDR  rank ed abo ve.
5 CFTR (linke d to Cy stic fi br o si s ) r a nked a bove.
6 KL  r a nked above.
When a va r ia n t i s  pr e sent i n multipl e par t i cipan ts and t he  r anks di f fer , the lo w es t  ran k is r epor t e d . See  Su ppl . Table
6 for  a  f ull ov erview  fo r all c arri er s .
Abbrev ia tion s: GT, gen ot y p e; Gn omAD e MAF, mi nor  all ele  fr e q uency  in GnomA D ex omes; MAC Ca se /Cont rol,
mi nor  al l ele coun t i n SKS C ca se s an d con trols , re spec tivel y .

 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

26

(A)  Proportion o f carr iers of gold s t a n dard mono g en i c variants in es t ablis hed genes whi c h 521
were also i d entif ied by Exomis er  w it hin the top X  r anking s  (X- ax is). Re sults f rom analyse s 522
with different Exomiser settings are depicted in dif fer en t colors: “KS D ” (red ) = KSD  as the 523
only phenot y pe;  “KSD +”  (gr een) = KS D and additional r el ated phenotypes included (se e 524
Suppl. Table 2); “KSD+, an y inh.”  ( blue) = KSD and related  p h enotypes, and  O M IM 525
inherit anc e r em oved fr o m the  sc or in g. (B) Violin plo t s  depicting a comparison of th e 526
distribut ion o f Exomis er  s cor e s  between gold standar d v ar ia n ts in establish ed KSD gene s 527
and all othe r  var i ant s  in all  other genes  (=” non-established”) for variant and phenotype-528
level scores, re spectivel y. The initial cutoff  s core fo r results filt ering is depi c t ed as  a gray 529
dashed li n e, an d the cutoff deemed a s  opt imal as a green dashed line ( in c ase they overlap, 530
only the green line is s een). The er ror bars r epresent t he s tand a r d deviatio n fr om th e mean. 531
(C)  Overview of Exomis er ’s  aut omated variant  class ification ba sed on ACM G  crit eria per 532
variant- par ticipant pairi n g  with i n  “no n- es t abli shed” (in blue) and establis h ed g en es  (in r e d ), 533
respectively. Th e n umbers indicat e the number  o f variants in eac h A CMG cat eg o ry. As 534
expected, for  n on-establis hed genes, where all v ar ian ts w er e c o ns ider ed for r a n k ing, all 535
ACM G  categor ie s (P , LP, V US, LB, B)  a r e represented  whil e for  the establis h ed g en es  the 536
variants preselected for disease r elev ance (gold standar d) do not include LB/ B  var i ant s . 537
Note that  t he majo rit y of  v ariants am ong es t a b l ished genes ar e c la s s ified as VU S  even 538
thou gh they repr e sent  t he gold s t a n dard variants used for benchmar ki n g , i llustrat ing h ow 539
the addit i on of de tailed  phenot ypic  dat a ( in this  case bioc hem ic al infor mation for  eac h 540
part ic ipant ) imp roves ACM G  cla ssificat ion c o mpared to  the Exomis er  auto mat e d  m et hod.  541
 542
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

27

Fig. 3 Gene-set overr epresentation for novel nominated genes and comparison 543
with rare variant enrichment analyses 544
(A)  Top 10 ge n e sets with overr epresented nove l nomina t ed genes . (B ) Venn diagram 545
comparing t he nove l nominated gene s (ranked top 1 by Exomiser) th a t  al so have nominal ly 546
si gn i f ic ant  ( p  < 0.05) gene-level  r are v ariant enric hm ent for  KSD in th e exte nded  Swis s  547
Kidney Stone Coh ort (SKSC)  a n d i n  t he U K Biob ank  ( U KBB ) for “cal culus of the kidney”.  548
 549
List of abbreviations 550
Abbreviation Full term
ABCC6 ATP binding ca sse tte sub fami ly C m embe r 6
ACM G Americ an C ol lege o f Me dical G e netic s an d G en omic s
AMP  As s oc ia tion for M olec ula r Pa t ho logy
A T P a d en os ine  t r ip ho s p ha te
B ben ign (A CM G categ o r y )
CA DD Combi ned Annot ation Dep e nde nt D eple t ion
CKD  c hr on ic k idney dise a s e
CT c omputed t omograph y
FDR  false di s c overy ra te
GAC I  ge neraliz ed ar teri al calc ifica t i on o f inf an c y
GO Gene Ont ology
GWA S  ge nome w ide a s sociati on  study
HH RH heredi t a r y  hypoph o s ph a tem ic ric ket s wit h hy percalc iuria
HPO Human Phen otype Ontolog y
IBD  infla mmat ory bow el di sea s e
KS ki dney sto ne
KSD ki dney sto ne di s ea se
KSF  ki dney sto ne f ormer s
LB lik ely benign (A C MG c a tegory )
LP  lik ely pathogeni c ( AC MG cat eg or y )
LP / P  lik ely pathogeni c /pat hogeni c
MAF  mino r  a llele  freq uency
MATK Mende li an Ana ly si s  Toolki t
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

28

Abbreviation Full term
MLPA  mul tiplex ligation -dep ende nt pro be a mplific ati on
MOI  mode  of inh erit anc e
NKSF non-k idn ey s t one forme rs
OMIM Online Me ndelia n  Inhe rita nc e in Man
OR  odds r atio
P  pathog enic  (AC M G c a tegory )
PPi  inorga nic pyropho sph ate
PXE pse udox anthom a e la st ic um
SKS C Sw is s  Ki dney S tone Coho rt
UKBB UK Bioba nk
VEP  Vari an t  Ef f e c t Pr edic to r  (E n s emb l)
VUS  va r i ant s  o f  unknow n s i gni fic ance
WES w hole ex ome s equenc ing
WGS  w hole ge nome sequ enc ing
 551
Declarations  552
Ethics approval and consent to participat e 553
Infor med cons en t was  given by all par tic ipant s . The genet ics of SK SC s t udy w as approved by 554
the Cant onal Ethics  Co mmission of th e C anton of Zur ic h (B ASEC 2021-005 8 9). The ABCC6  555
study  wa s  appr ov ed  b y t he Ethical  C o mmittee  of  the Ghent Univ er s it y H os p i t al, a n d the 556
tenet s  of t he Declarat ion of  Helsi n k i wer e f oll owed.  557
 558
Availability of data and materials 559
The main datasets s uppo rting th e  conclusion s  of  t his  ar ticl e ar e i n c luded with i n  t he ar ticle 560
(and its additional files), and avai lable  fr om ou r  g en omic  br ows er : http s ://s k s c-variant -and-561
biochemistry. shinyapp s.io/exomis er -candidates/ . An y addit i o nal  d a t a a vai l able will b e  562
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

29

shared upon r eques t  to the corr es p onding author s  (except for  per-pa t ient WE S  dat a f or data 563
pro tection reasons). 564
The gene-level a n d v ariant- level as socia t ion s u mmary statistics fr om the U K Biobank s amp l e 565
are fr ee ly ac ce ssible from  t he AstraZe neca Phe WAS Portal ( h ttps:// azphe w a s. com/ ).  566
The code u s ed f or this s t udy i s  availa b l e f ro m th e f ollowi n g  GitH ub r epositor y: 567
htt ps : / / g it hub.com/PetJana/optimizing_exomis er _c om mon_diseas e .  568
The Exomis er  tool, along with the suppor ting resources , i s fr eel y available and  ac cessible 569
fr om th e fol lowing GitHub  r eposi t ory: ht tps:/ /github. com/exomis er / Exomi ser .  570
MA G M A - the soft w ar e us ed fo r gene -level  enrichment analysis  i s  f reely av ailable, along 571
with the suppor ting resources , from  h ttps://cn cr.nl/resea r ch / magma/ .  572
 573
Competing interests 574
The author s  declare t hat they have no competing inter es t s . 575
 576
Funding 577
National Center  f or Com pe tence in R es ear c h  N CCR Kidn e y.CH , funded by  t h e Swis s  National 578
Sci en ce Foundat ion (183774) and th e University of Zurich to OB, CA W , RB G . CAW was 579
support ed by a  gr ant fro m the Swis s N at i o nal  Science F ou ndation ( 100072 28).  580
 581
Authors' contributions 582
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

30

Study de sign a n d c oncept ion J.P., R.B. -G., and C .A.W.; re cruit ment o f  p a r tic ipants C.A.W. , 583
O.B and O .V .; generation and int e rpretation o f dat a J .P., C.A.W., R.B.- G., J. M ., I. R.-A, E.M .C . 584
D.T., J .V. W ,  O. V; manu script  wr iting J.P. and R.B.- G .; manu s cript r evi ewing and editing all 585
autho rs. 586
 587
Acknowledgements 588
We ar e v er y g r ateful to  al l study part ic ipant s, as wel l as s t a f f c o l lecting t he data, without 589
whom th i s study would not have bee n pos s ible .   590
  591
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

31

References 592
1. Ngueng ang Wak ap S,  Lam b er t DM, Ol ry A, Rod well C , Gu eydan  C, La nn eau V,  et a l. 593
Estima ting cumula t i ve poi n t  pr e val en ce of ra re d i s ea se s: an aly si s o f the Or pha ne t datab a se. Eu r J 594
Hum Gene t EJHG . 2020 Feb;28 (2) :1 65–7 3. d oi:10.103 8 /s41431 -019 -0508-0 Pub Med PM ID : 595
3152 7858; Pu bMed Cen tral PM CI D: P MC 69 74615. 596
2. Gargano M A, M a t e n t zoglu N, Coleman B,  Addo-La r tey  EB, An ag no s to poulo s  A V, A nde r t on J, 597
et al. The Hum a n Ph enotyp e O nt ol o gy in  2024: p henotyp es around the  worl d . Nuc leic A c ids R e s. 598
2024  Jan 5;52 (D1) :D1333 –46 . doi :10 .109 3/nar /gka d1005  599
3. Karc z ew s k i KJ, F ranc iol i LC, T iao G, C ummi ngs BB, Alföl di J, W a ng Q, et al. The mutati on al  600
co nstrain t sp ect rum qua nt i fied from va r i a t i on in 1 41,456 h uman s. N a tu r e .  2020 Ma y 601
1;581 (7809) :434– 43. doi :1 0.1038 /s4158 6-020 - 2 308 -7  602
4. Amberger JS,  Bocc hini CA, Schi e t t ec at te F, Scott AF , H a mo s h A. O MI M.o rg: Onlin e  Mendel ia n 603
Inheri tanc e in  Ma n ( O MIM® ), an on lin e c a t a log o f hu man ge ne s  an d ge net ic di s o r der s .  N uc l eic  Acid s 604
Res . 2015  Jan ;43( Dat aba se i ssue ): D789 -7 98. d oi:10.109 3 / na r/gk u1205 Pu bMe d P MID : 25428 349; 605
PubMe d Cen tr a l PM CI D: P MC4383 985.  606
5. Amberger JS,  Bocc hini CA, Sco tt AF , H am o s h A . O M IM. org: le ve ragin g know ledg e ac r o ss 607
pheno t y p e-ge ne r e latio ns hip s .  N uc leic  A cids Re s . 201 9 Jan 8;4 7 (D 1 ): D103 8–43. 608
doi:1 0.1093 /nar /gky1 151 PubMe d PMI D:  304456 45; PubMe d Cen tra l PM CI D: P M C6323 937.  609
6. Minton K. Pr e dic ting  varian t  p athog enic it y w ith AlphaMi sse n s e . N a t Re v Ge net . 20 23 610
Dec;2 4 (12):804 . d oi:10 .103 8/s41576 - 0 23-00668 - 9  PubMe d PM ID : 378 21682. 611
7. Jaga na than K,  Kyriazopou lou Pa nagi oto p oulou S , McRa e  JF, Darb andi SF, K nowle s  D, L i YI, e t  612
al.  Pr edicting  Spli cing  f r om Pr i ma ry Se qu ence  with D eep  Lea r ni ng. C el l. 2019  Ja n 24;17 6(3) :535-613
548. e24. doi :10.1016 / j.c ell.20 18.12 .01 5 PubMe d P MID: 3 0661751 .  614
8. Rentz s c h P , Wit ten D, C oope r  GM , S hend ure J, Kirc h er M. CA DD: p r ed ic ting t he  615
dele te r i ou s n e s s of vari a nts th roughou t t he h uman ge nome . Nucl eic A c id s R es . 20 19 J a n 616
8;47(D1 ): D886– 94 . doi:1 0.1093 /na r/gky1 016 617
9. Ve sti t o  L, Ja c ob sen J O B,  Wa lker S , Cipria ni V, Harri s NL, Hae nd el MA , et a l . Ef fic ie nt 618
reint erpr et ation o f ra re di se a se c a se s  u s i ng  Exom is e r . NPJ Genomi c M ed. 2 024 D e c 18;9(1):65 . 619
doi:1 0.1038 /s41525 -024 -00 456-2 P ub Me d PM ID: 39695 184; PubM ed Ce ntra l PM CI D: 620
PMC116 55964 .  621
10. Mao D, L iu C , W a ng L , Ai -O ur an R, D ei sse roth C , Pa s up uleti S , e t  al. AI -M ARR VEL -  A  622
Know ledge -Drive n A I Sy stem f or Di ag no sin g Mendel ian Di sor d e rs. NEJM A I. 202 4 May;1(5 ). 623
doi:1 0.1056 /aioa 2300009  P ubMed PMI D : 38 962029; PubMe d Cen tr al PMC I D : P MC 1122178 8.  624
11. Zha o W, Wu C , Fa n Y, Qiu P , Zhang  X, S un  Y, et a l. An ag entic sys tem f or ra re di se a se 625
dia gnosi s  w ith tr a ce a ble r ea soning .  N a t u re. 2026 Mar ;651 (8106 ):775– 84 . doi:1 0 . 1038/s41586 -025 -626
1009 7-9 PubM ed PMI D: 4 1708847 ; Pub Med C e nt r al PM CI D: PMC12999 473 .  627
12. Sa lfa ti EL , Spe ncer E G, To pol SE , Mu s e  E D, Rued a M ,  Luc a s JR, et al . Re -analy s i s o f w hole -628
ex ome se quenc ing da ta  unc over s  novel diagnos tic varian ts and i mpr o ve s molec u lar dia gno st ic  yi eld s 629
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

32

for s u dd en dea t h and idi op athic di s e a s e s. Gen ome  Med . 201 9 Dec 1 7;11 (1):83 . d o i:10.118 6/s13073 -630
019-07 02-2 PubMed  PM ID :  318478 83; P ubMed C ent r a l P MCI D: PM C69164 53.  631
13. va n Slobb e M, va n Hae ringen  A, Vi sser s L EL M, Bijlsma E K, Rutt en J W, Sueri nk  M, e t al.  632
Rea naly si s of whol e- exome  seq uencin g ( WES) dat a of chil d r e n with n e ur o d evelop mental di sor der s  in 633
a st andar d pa ti ent ca re cont ex t . Eur J Pe dia t r . 20 24 Jan;18 3 (1) :345–55.  doi :10.1 0 07/ s004 31 -023 -634
0527 9-4 PubM ed PMI D: 3 7889289 ; Pub Med C e nt r al PM CI D: PMC10858 114 .  635
14. Li  N ,  Lim BW X, Thompson ER, M c In erny S , Zethov en M, Che a s ley D, e t a l . I nve stiga t i on of 636
monog enic caus e s of familial  br ea s t ca ncer: da t a  f r o m th e BEAC CO N  c a se -cont rol  stu dy. NP J Br ea st 637
Canc er . 2021  Jun 11;7 (1) :76 . doi:10 . 1038 /s 41 523 -021 -002 79-9 PubMe d PMI D : 34 117267 ; PubMed 638
Cen tral P M C I D: P MC8 196173.  639
15. Gr a y MP , F atkin D, Ingle s J, Robe rt son E N, Fig t r ee  GA. G ene t i c te s t i ng in c ardiov a s c ular 640
dise a se. M ed J  Au st. 202 4 May 6 ;220 (8): 428– 34. doi:1 0 .5694/mja2 .52278 Pu bMe d PMI D: 3857 1440.  641
16. Voll st edt EJ , S chaa ke S , Lohma nn K, Pa d manabh an S, B r i ce A, L e sage S , et al . Embrac ing 642
Monoge nic P arkin son’ s  D i sea se : T he MJF F G lo bal G ene tic  P D Coh ort . Mov Di sor d O f f J Mov  Di s o rd 643
Soc . 202 3 Feb;3 8(2 ):286 –30 3. doi:10 .100 2/mds. 29288 P ubM ed P MI D: 3669 2014.  644
17. Barbie r M, Wallon D, L e B er I . Monog e ni c inheritanc e in ea r ly -on se t  deme ntia : il l ustra tion  in 645
Alzheime r’ s di sea se and front otemp oral l obar deme nt i a . Ge ria tr P s y chol Neurop s yc hiatr Vi eil.  2018 646
Se p 1;16(3 ):289 –97 . doi :10 .1684 / pnv .20 18.0 744 PubMe d PM ID: 3016843 5.  647
18. Bonne fon d A , Unnikri shnan R , Do ria A, V axil laire M, Ku lkarni R N, Moh a n V, et al .  Monogeni c 648
dia bet e s . Nat Re v Di s Prime r. 2023 Mar 9 ;9(1) :12. d oi :10.103 8/s41572 - 0 23-00421 -w  PubM ed P MID : 649
3689 4549. 650
19. Ghorb anpour A, Roha ni P, S hah rokh S , Di mitrov G, To tonc hi M, Dimi t rov S. Mon o ge nic form s 651
of infla mmato ry bow el  dis ea se : Ge netic  mec hanism s ,  mod els, and cl ini cal impl ic a tion s. Mol  M ed 652
Camb  Ma ss. 202 6 Feb  19;32 (1) :26.  doi :1 0.11 86/s1002 0-026 -0142 4-5 PubM ed P MID : 4 1714924;  653
PubMe d Cen tr a l PM CI D: P MC1291 8551.  654
20. Je ff eri s  J ,  H u d son R,  Lac aze P, Ba k shi A, H awl ey C, Pa tel C, e t  al. Mon og enic and p oly geni c 655
co ncept s in c hronic k idney  di sea s e ( CKD ).  J N e p hr o l. 2024 J a n;37 (1) :7–2 1. doi :10 . 1007/s 4 0620 -023 -656
0180 4-8 PubM ed PMI D: 3 7989975 ; Pub Med C e nt r al PM CI D: PMC10920 206 .  657
21. Münc h J, P etr ovska J, F iguei r o -S ilva  J,  Ru bio-Ali ag a I, C abell o EM, Iva nov ski I, e t al . De ep  658
bioc hemic al phe no typing r e veal s pr ogno stic value  o f ra re gen e t i c va r i an t s  i n adult  k idney s ton e 659
dise a se. J Clin I nve st. 202 6 Ma r 2;136(5 ).  doi:10.11 72/JC I1 96277 P ubM ed P MI D: 4 1766 659; Pub M e d 660
Cen tral P M C I D: P MC1 2948434 .  661
22. La ver TW, Pa t e l KA. M atu rity on se t dia be te s  of t h e young  and b eyon d: th e chan gi ng fa ce o f 662
single -g en e dia be te s .  Eu r J Endoc r i nol . 2 02 5 Aug 29 ;193(3):R25 –9 . doi :10. 1093 /ej endo/lva f172 663
PubMe d PM ID : 4081928 4; PubM ed C e ntral PM CI D: PMC12404 303.  664
23. Gr o opma n EE , Povy s i l G , G o ld stein  D B,  Gha r a vi AG . Rar e g ene tic  caus e s of c ompl e x kidney  665
and ur o logic al di se as e s. N at R ev Nephr ol . 2020 Nov;1 6(11) :641–5 6 . doi:10 .1038 / s41 581-020-032 5 -2 666
PubMe d PM ID : 3280798 3; PubM ed C e ntral PM CI D: PMC77727 19 .  667
24. Khan  A, Sha ng N, Ne s to r J G, We ng C, H ri pc s a k G, H arr i s PC,  et al. P ol yge nic ri sk a lt e rs th e 668
pene tranc e o f mon ogen ic  kidne y dise a se . Nat Commu n. 2023 De c 14;1 4(1 ):8318. 669
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

33

doi:1 0.1038 /s41467 -023 -43 878-9 P ub Me d PM ID: 38097 619; PubM ed Ce ntra l PM CI D: 670
PMC107 21887 .  671
25. Geviti A ,  Paga no L, G ra s s i  M, Sa rac en o C,  Fac coni A, Fo st i n elli S , et al.  Cumul ativ e I nc idenc e 672
in Mono genic  Alz h e imer’ s D i sea se a nd Fr ontot empor al Dem e ntia : G ene -G ene I n terac ti on Ef fec t.  Int 673
J Mol S ci. 2026 May  2;27(9 ). d oi :10.339 0 / ij ms 27 094081 Pub Med P MI D: 4212 365 9; Pu bMe d Ce ntr al 674
PMC ID : PM C131 64024.  675
26. Murr a y MF,  Khou ry MJ, Abul-Hu sn NS . A ddre ssing  the r outin e f ailur e  t o  cl in icall y ide nti fy 676
monog enic cas e s of com mon di se as e. Ge nome M e d . 2022 J u n 7;14(1 ):60 .  doi:10. 1 186/s 130 73 -022 -677
0106 2-6 PubM ed PMI D: 3 5672798 ; Pub Med C e nt r al PM CI D: PMC91754 45 .  678
27. Sme dley D , Ja cob sen JOB, Jäge r M, Kö hle r S, Holtgrew e M, S chubac h M, et a l . Nex t-679
gen era tion diag no stic s  and di sea s e-ge ne  discove r y  with t he Exomise r. N at P rot oc. 2 015 680
Dec;1 0 (12):2004 – 15. doi :1 0.1038/ npro t. 2015.12 4 PubMe d P MI D : 2656262 1; Pub Med C e nt r al 681
PMC ID : PM C546 7691.  682
28. Cipria ni V, Pontik o s  N , Arn o G, Se r g ounio tis PI, L en a ss i E, Tha wong P , et a l.  An Imp roved 683
Phen o t y pe -D r iv en Too l fo r Rar e Mend el i an Vari an t  P r io r itiza tion : Be nchma r k ing E x omiser on R ea l 684
Pati e nt  Whole -Exome  Da ta. Gen e s. 2020  A p r  2 3;11(4 ). doi : 10.3390/g en e s 11 0404 60 PubMed PMI D: 685
3234 0307; Pu bMed Cen tral PM CI D: P MC 72 30372. 686
29. Sme dley D , Smith KR, Ma r t in A, Thoma s EA, Mc D o n agh EM, Cipri ani V,  et al . 1 00, 000 687
Genome s Pilo t  o n Rar e- Di s ea se D i agn osi s in Heal th C a r e  - P relimina r y  R epor t. N E ngl J  Med. 2021  688
Nov 11 ;385(20) :186 8–80. do i :10.1056 / N EJMoa2035 790 Pub Me d PMI D: 347582 5 3; PubM ed Ce ntra l 689
PMC ID : PM C761 3219.  690
30. La urie S, Pi scia D, M a t a l onga L, Corv ó A, Fernán d ez-Callejo M, G arc ia -Lin are s  C,  e t  al . T he RD -691
Conne c t Ge nome -Ph eno me A naly s i s Pla tform: Ac c ele ra t i ng dia gno si s , r e sea rc h, a nd g ene di sc overy 692
for r are di se a se s .  H u m Mu t a t .  2022 Jun; 4 3(6):717 –33 . doi :10. 1002/h umu.2435 3 PubMe d P MID: 693
3517 8824; Pu bMed Cen tral PM CI D: P MC 93 24157. 694
31. Waghe la B N, P and it R J ,  Puva r A, Shah F D,  Pat el PS , Vor a H, e t al . Id enti fic a tion o f nov el 695
ex onic variant s cont ributing  to  her edita r y brea st and ovari an canc er in w e st In dia n popu latio n. 696
Gene . 2 023 Fe b 5;852 :147070 . doi:10.10 16/ j .gene .2 022.147 070 Pub Med P MI D : 3 642768 0. 697
32. Vadg ama N , Amee n  M, Sunda r a m L, G a d dam S,  G i ffo rd C,  N a sir J , et a l. D e nov o a nd 698
inhe r it ed varian t s in c oding and regula to r y  regions in gen etic  car diom yopathi e s. Hum Genomi c s. 699
2022  N ov  10;16 ( 1 ):55 . doi:1 0 .1186/ s 4 02 46-022-0 0420 -0 Pub M e d P MI D: 36357 92 5; PubM ed Ce ntra l 700
PMC ID : PM C964 7983.  701
33. Coop er st ein IB, Ma r w aha S , Ward A , Kob ren S N ,  Car t e r  JN, Whe eler  MT, et al.  An optimized 702
va r i ant prio ritizatio n pr o ce s s  f or ra re di sea se d iagno s tics : reco mmen dati on s for E xom is e r  a nd 703
Genomi se r. G enome M ed . 2025 O c t  2 1;1 7(1):127 .  doi:10 .11 86/s130 73-025 -0154 6 -1 PubM ed P MI D: 704
4112 1346; Pu bMed Cen tral PM CI D: P MC 12 539062.  705
34. Barga gli M, S cog lio M, Howl e s  S A, Fu st er D G . Ki dney s tone di s ea se: risk fa ct ors, 706
pathophy s i ology and man ag emen t. N a t Re v Nephr ol. 20 25 Nov;21 (11):7 94 –808. 707
doi:1 0.1038 /s41581 -025 -00 990-x PubM e d PMI D: 4079 0363.  708
35. Si ngh P, Harri s PC , S a s  D J, L ie ske J C. The ge netic s o f ki dney s tone di s ea se a nd 709
nephroc alc in os i s. Na t Rev  Ne phrol . 2022  Apr ; 18 (4):224 –40 . doi :10. 1038/ s 41 581 -0 21-005 13-4 710
PubMe d PM ID : 3490737 8.  711
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

34

36. Hao X, Shao Z , Zha ng N, Jiang  M, Cao X , L i S, et a l. Int egrativ e gen om e -wide analy ses id en t i fy  712
nov el loc i as s o cia ted wit h ki dney s tone s and prov ide in sight s in to it s gene t i c arc hi tectu re. Nat 713
Commun.  2023 Nov  18;14(1 ):74 98 . doi:1 0 .1038/ s 4 1467-023 -43 400-1 PubM ed  P MID:  379804 27; 714
PubMe d Cen tr a l PM CI D: P MC1065 7403.  715
37. Lo vegrove  CE, Gold swor thy M, H a l ey J, S mels er D, Gor v in C , Hanna n F M, e t  a l. G e netic  716
va r i ant s  pr edi s po sing t o an inc re a s e d ri sk  of kidne y s tone di se a se. J Cli n Inve st. 2 025  Aug 1;1 35(15). 717
doi:1 0.1172 /J CI18691 5 Pub Med P M I D: 4 0 372791;  PubMed Ce n t ral PM CI D :  P MC1 232139 6. 718
38. Sa deghi- Ala vijeh O , C han MMY , Mooc hh ala  SH, Howle s S , Ga le D P, B öc kenh au er D. Ra re 719
va r i ant s  i n th e s odium-d epen d en t pho s p hate tr a n s po rt er ge ne SL C34A3 ex plain  missing  heri tabili ty  720
of urina ry  stone di sea s e .  Kidney  Int . 2023  N ov ;104(5) :975 –84. d oi :10.1016 / j.k int . 2023.06 .019 721
PubMe d PM ID : 3741439 5.  722
39. Martin AR, Willi ams E, Fo ulg er RE, Leig h S, Dau ghe rty LC , N i b lock  O ,  e t al. P anel A pp 723
crow ds ou rc e s  exper t kno wledg e t o e st a b lish con sen su s di agn o s tic  gene pa nel s. N at Ge net . 2019  724
Nov;51(11 ) : 1560–5 . doi:10.1 038 /s4158 8 -019-0528 -2 Pub Med PMI D: 316 76867.  725
40. Bonny  O , Fu ste r  D , S eege r  H, E r na nd ez T,  Buc hkremer F,  W u er zn er G , et al. The S wiss  Kidn ey  726
Stone  Coho rt : A Long i t u dinal, Mul t i cen tri c, O bs ervati ona l C ohor t to S tudy Cours e a nd Cau s es o f 727
Kidne y Stone  D i sea s e in Sw it z erland . Kid ney  Bl ood P re s s Re s. 2023;4 8 (1) :194–20 1 . 728
doi:1 0.1159 /00052 9094 Pu bM e d PM ID : 36780 886. 729
41. Yu G, Wan g LG, Han Y, He QY . c luster Pr of iler: an  R pac kag e for comp a r in g biolo gic a l theme s 730
amon g gene  clu ster s. O mic s  J  In tegr Biol .  2 012 May ;16(5):284 –7 . doi :10. 1089/ omi.2011 .0118 731
PubMe d PM ID : 2245546 3; PubM ed C e ntral PM CI D: PMC33393 79 .  732
42. Gu Z, H übsch man n D. simpli fy Enrichmen t: A Biocon du ctor Pac kage  for  C lu s te ring  and 733
Vi sualizing Func t i on al Enric hmen t Re sul t s .  G e nomic s P rot eomic s  Bi oin forma tics . 2023  734
Fe b;21(1 ):190 –2 02. doi: 10 .1016/j.gp b .20 22.04 .008 Pub Me d P MI D: 356800 96; Pu bMed C ent r a l 735
PMC ID : PM C103 73083.  736
43. de L eeuw  CA , Mooij J M , He ske s T,  Po sth uma  D. MA G M A: ge ne raliz ed ge ne - s e t a nalysi s o f 737
GWA S  d ata . P LoS C omput Biol. 2 015 Apr; 11(4): e10 04219. doi:10 .13 71/ j ou r na l .pc b i.100421 9 738
PubMe d PM ID : 2588571 0; PubM ed C e ntral PM CI D: PMC44016 57 .  739
44. Roman el A, Zh ang T , Eleme n t o O , Demi c heli s  F . EthSE Q: ethni ci ty a nnota tion fro m whol e 740
ex ome se quenc ing da ta . Bioi nfo rma O x f Engl. 2017 Aug  1;33(15):24 02 –4. 741
doi:1 0.1093 /bioin forma tic s/b tx165  Pub Med PM ID : 28 369222; PubM ed C ent ral P M C I D : 742
PMC581 8140 .  743
45. Manic haik ul  A, Myc hale cky j JC, Ric h SS , Dal y K , Sale M, Chen WM. Rob u st relatio nship 744
infer enc e in genom e-w id e a ss ocia t i on  st udie s. Bi oin fo r m a Oxf Eng l. 2010  N ov  15; 26(2 2):2867 –73 . 745
doi:1 0.1093 /bioin forma tic s/b tq559 P ub Med PM ID : 2092 6424; Pu bMe d C ent ral P MCI D: 746
PMC302 5716 .  747
46. Purce l l  S,  N ea le B, T odd -Bro wn K, Thomas L,  Fer reir a MAR, B ende r  D, e t  al. PL INK : a tool  se t 748
for whole -gen ome a ssoc ia tion an d popu lation -ba s e d l inka ge an al y se s. Am J Hum Gene t. 200 7 749
Se p;81(3 ):559 –7 5. doi:1 0 .1086/51979 5 P ubMed P M I D: 1 7701901 ; Pub Med Ce n t r al PMC ID: 750
PMC195 0838 .  751
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

35

47. Wang Q, Dhind s a RS , C ar s s  K,  H a r pe r  A R,  N a g A, Ta chmazidou I, et al. Ra re va r ia n t 752
co nt ribu tion  t o  hum an di s ea s e in 281,1 0 4 UK Bioba nk ex omes . Na tur e .  2021 S ep 1;59 7(7877) :527 –753
32. doi:10.10 38 /s4158 6-021 -03855 -y  754
48. De Vi lde r  EYG , Ca rdoen S, H ose n M J, Le S aux  O , D e  Zaey tijd J , L er o y BP , e t  al . Pa t h og enic  755
va r i ant s  i n th e AB CC6 g en e are a ss ocia te d with a n inc r e a s e d  r i s k for  i s c hemic  s t ro ke. Br a in Pat hol.  756
2018  N ov  1;28(6):8 22 –31. doi :10.11 11/b pa .12620  757
49. Van Gils M , De pa uw J, Couc ke P J, A erts S , Versc hu ere S , Nol le t  L, e t  a l . Ino rga nic 758
Pyropho sph ate Pl a sma L evels Ar e D ec r ea s ed  in P seudox an thoma Ela s tic um Pa t i e n t s a nd  759
Hete roz y gou s Ca rr i e rs but D o No t Cor relate w ith t he G eno type or   Ph eno type . J C l in Med.  2023 F eb 760
27;12 (5) . doi:10 .3 390/jcm12 051893 Pub Med PM ID : 369 02680; P ubM ed C ent ral P MCI D: 761
PMC100 03929 .  762
50. Brunkhor s t  M, Brunkho r s t L , Ma rten s H ,  Papizh S, B e s ou w M, G ra s e mann C, e t  al. 763
Pre s enta tion an d  outcome in ca r rie rs o f pathog enic vari ant s in S LC34A1 a nd SL C3 4A3 e ncoding  764
sodium -pho sph at e tran sp orter N PT 2 a a nd 2c. Ki dney I nt .  2025 J an ;107(1 ):116 – 2 9. 765
doi:1 0.1016 /j.ki nt . 2024 .08. 035 Pu bMed  PMI D : 3946155 7.  766
51. Zhu Z, Bo-Ran  H o B, Chen A, A m r h ei n J, A petr ei A, Ca r p e nte r  T O , e t  al. An up dat e on c linic al 767
pre sen tati on and  re spon se s t o the rapy o f pati ent s  with h eredi ta r y  hypopho sp hat emi c ric ket s  with 768
hyp er c alc iuria (HHRH ) . Kidney In t. 2024 Ma y;105(5) :1 058–76. d oi:10.10 16 / j .kint . 2024 .01.031 769
PubMe d PM ID : 3836499 0; PubM ed C e ntral PM CI D: PMC11106 756.  770
52. Breegg eman n MC,  Ha r ri s P C, L ie ske JC, T asia n GE, Wo od K D . The Ev olvin g Role o f G e ne tic 771
Tes ting i n Monogen ic Ki dney S ton e Di se a s e : Spotlig h t  on P rimary Hyp er o xaluri a . J U rol. 2024 772
Nov;212 ( 5 ) : 649–59 . doi:10.1 097 / J U.000 0 0000000 04147 P ubMed P MI D: 3909 3847. 773
53. Gibney  EM, G oldf arb DS . T he a s s o cia tion  of neph rolithi a sis wi th cystic fib r o si s. A m J Kidne y 774
Di s O f f J Natl Kid n ey F ound. 200 3 Jul ;42( 1):1– 11 . doi:1 0.1016 / s 0 272-6386 (03 )004 03-7 P ubM ed 775
PMI D: 1283 0451.  776
54. Dang J ,  Cheva lie r K, L etave rnie r  E, Ti s s a n dier C, Moua wad S, Deb ray D , e t  al. Ki dn ey 777
inv olveme nt  in Wil son’ s di se a s e : a revi e w of the  lit era ture . Clin K idney J .  2024 A pr;17(4 ): s fae058 . 778
doi:1 0.1093 /ck j/ s fa e05 8 PubM ed P MID : 38 660122; PubMed Cen tral PM CI D : P MC 1104051 7. 779
55. Hong S Y, Xia  Q D , Xu  JZ, Li u C Q, Sun JX, Xu n Y, e t  al. Id e nt i fica tion o f t h e pivo t a l rol e of S PP1 780
in k idney  s to ne di s e a se  ba sed on mu lt i ple bioi nf or ma tic s an alys i s. BMC Me d Ge n omics. 20 22 Ja n 781
11;15 (1) :7. doi:10 .1186/ s 1 2920 -022-01 1 57-4 PubM ed  P MI D :  350166 90; Pub Med Cen tr a l PMC ID : 782
PMC875 1247 .  783
56. Nie M, Ba l MS, Y ang Z , Liu  J, Rivera C , We nz e l A, e t a l. Mucin - 1  Inc rea se s R enal  TR PV5 784
Activ ity In Vi tro, a nd Ur in a r y  Le vel As so ciate s wi t h  Calc ium Neph rolit hia si s in Pa t i e nts. J Am S oc 785
Nephr ol JAS N. 2016  N o v;27 (11) :344 7–58 . d oi:10.168 1 / AS N.20 15101100  Pub Med PMI D: 27 036738; 786
PubMe d Cen tr a l PM CI D: P MC5084 893.  787
57. Le t a verni er E,  Kauf fe ns tein G, Hugue t L , Navasi ol a va N, B oud e r lique E,  Tang  E, et al. AB CC6 788
De fici ency  Promo te s  D e velopm e nt  o f Ra ndall  Plaqu e . J Am Soc  Neph rol JA SN. 20 18  Sep;29 (9 ):2337–789
47. doi:10.16 81 / AS N .20 1710114 8 Pub M ed P MID: 2 9991491 ; PubM ed Ce n t r al PM CI D :  P MC611567 1.  790
58. Fa r rell  D ,  U rib a r ri J, P i t m an TR, Lebw ohl M, Rei n JL. T hre e Peopl e  Wit h  R ecurr ent 791
Nephr olithia si s an d Het erozygou s AB C C6  Mutati on s. Kid ney Med . 2026 Apr;8 (4) :1 01 271. 792
doi:1 0.1016 /j.xk me.202 6.10127 1 PubM e d PMI D: 41 908612;  Pu bMed Cen tral PMC I D : P MC1301956 5.  793
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

36

59. Mat suz ak i Y, Nak ano A, Jia ng QJ, Pulkk in en L , Uitto J. Ti s s ue -spec i fic expre s s ion  o f  the AB CC6 794
gen e. J Inve s t D erma tol. 2 005 N ov;125 (5 ):900–5 . doi:10.11 11 / j .0022 -202X .2005.2 3 897.x PubMed 795
PMI D: 1629 7187.  796
60. Bauja t G, Be s a nçon A. Gen e r a lize d Arte r i a l Calc if ic ation o f In fan cy ( GA CI ). A rch P e diatr 797
Or g ane Of f Soc  Franc ai s e P edia tr. 2 024 S e p;31(4S1 ):4 S21 -24S 26. doi :1 0.1016 /S09 29-693X(24)00 153 -798
2 Pu bMed PMI D: 39343 469.  799
61. Pfa u K, Le ngyel I, O ssewa a rde -van No rel  J, v an L eeuw en R, Ri s s eeuw S, L ef t he r i ot i s  G , et a l. 800
Ps eudox an thoma ela stic um - Gene tic s , p athophy siol og y, and  cl in ical pre s en ta t i on . Prog Re tin Eye 801
Res . 2024  Sep;1 02 :10127 4. doi:10 .1016/j .pre teyer e s.2024 .101274 PubM ed PM ID :  3881 5804; 802
PubMe d Cen tr a l PM CI D: P MC1200 4504.  803
62. Ralp h D, A llaw h R, Te r ry I F , Te r ry S F, Ui tt o J, Li  Q. Kidney  Ston es are Prev al ent in I ndividu als 804
wi t h P s eu doxan thoma  El a sticum , a Gen e tic  Ectopi c Miner aliz a t io n Di s o rde r. In t J Derma tol  Ve ne reol. 805
2020  Dec;3(4 ):19 8 –204. doi:10 .109 7/ jd 9. 000000 0000000 126 PubMe d PM ID : 349259 49; PubMe d 806
Cen tral P M C I D: P MC8 680818.  807
63. Le t a verni er E,  Boud erliqu e E, Za wors k i J , Martin L , Daudon M . P s eudox anth oma Elas ticum, 808
Kidne y Stone s  a nd Pyropho sph at e: F r o m a Rare Di sea s e to Ur olithia si s an d Va sc ul ar Calc i fica t i on s . 809
Int J M ol S ci. 2019 Dec  17;20 (24 ).  doi:10. 3 390/ijms2024635 3 PubM ed P MI D: 3 18 61118; PubMe d 810
Cen tral P M C I D: P MC6 940945.  811
64. Li  Y, L i Y. Re s e arch ad vanc e in Ra ndall pl a que of kind ey  s t one . Zhong  Na n Da Xue X ue Bao Yi 812
Xue Ban. 202 0 Apr 28;45 (4) :43 5–9. d oi :1 0.11817 / j.i ssn.1672 -73 47.2020 .190575 P ubMed P MI D: 813
3287 9069. 814
65. Auwe r x  C, Jõ elo o M , Sad le r MC, Te si o N, Ojave e S, Cl ark C J, e t  a l. Ra re c opy-numb e r  varian ts 815
as modula tors o f c ommon di sea s e s usc e ptibil i t y . Genom e Med .  2024 Ja n 8;16 (1): 5. 816
doi:1 0.1186 /s13073 -023 -01 265-5 P ub Me d PM ID: 38185 688; PubM ed Ce ntra l PM CI D: 817
PMC107 73105 .  818
66. Yua n X, Su  J, Wang J, Dai  B, Sun  Y, Zha ng K, et al. R e f i n ed pre f erenc e s  of pr i o r iti zer s  improve 819
intell igen t dia gno si s  for Men d elian di se a s e s . S ci Re p. 2024  Feb 3 ;14 (1) :2845. doi : 10.10 38/s4159 8-820
024-53 461-x PubM ed P MI D: 3831 0124; Pu bM e d Cen tral PM CI D: P MC10 838329.  821
67. Ree se JT, Chimir ri L, Br i dge s Y, Dani s D, C a ufield JH, Gargano MA, e t  al . S y stem atic  822
benc hmarkin g demon st r a te s  large l a nguage  models hav e not reac h ed the di agno stic acc ura cy of 823
tradi tional ra r e - d i s e a s e deci sion supp ort tools. Eur J Hum Gen et EJH G. 2026 A p r;3 4(4 ) : 498 –504 . 824
doi:1 0.1038 /s41431 -026 -02 054-5 P ub Me d PM ID: 41735 669; PubM ed Ce ntra l PM CI D: 825
PMC130 46788 .  826
68. Za mpagl i one E, M a he r M, Plac e EM, W a g ner NE, DiTroia S, Chao  KR, e t al. Th e i mport a nc e o f  827
automa t io n in ge ne tic d iagno si s: Le s son s from a nalyzing  an inh e r i ted  r e t i nal d eg e nera tion c ohor t  828
wi t h t he  M endeli a n Analy s i s Tool kit (M A TK). Gen et M ed O ff J Am Coll  M ed G ene t . 202 2 829
Fe b;24(2 ):332 –4 3. doi:1 0 .1016/j.gim .202 1.09 .015 Pub Me d P MI D: 349064 70; Pub Med C entra l 830
PMC ID : PM C920 0473.  831
   832
 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint

 . CC-BY 4.0 International licenseIt is made available under a
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.(which was not certified by peer review)preprint
The copyright holder for thisthis version posted November 23, 2026. ; https://doi.org/10.64898/2026.11.20.26368494doi: medRxiv preprint
