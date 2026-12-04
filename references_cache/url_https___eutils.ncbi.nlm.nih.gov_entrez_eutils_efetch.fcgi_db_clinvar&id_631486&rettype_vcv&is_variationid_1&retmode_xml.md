---
reference_id: url:https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=clinvar&id=631486&rettype=vcv&is_variationid=1&retmode=xml
extractor_version: 1
url_source_version: 2
title: "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=clinvar&id=631486&rettype=vcv&is_variationid=1&retmode=xml"
content_type: url
---

# https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=clinvar&id=631486&rettype=vcv&is_variationid=1&retmode=xml

## Content

<?xml version="1.0" encoding="UTF-8" ?>

<ClinVarResult-Set><VariationArchive VariationID="631486" VariationName="NM_002478.5(MYOD1):c.557dup (p.Arg188fs)" VariationType="Duplication" Accession="VCV000631486" Version="8" RecordType="classified" NumberOfSubmissions="2" NumberOfSubmitters="2" DateLastUpdated="2026-04-13" DateCreated="2019-11-16" MostRecentSubmission="2025-08-03">
  <RecordStatus>current</RecordStatus>
  <Species>Homo sapiens</Species>
  <ClassifiedRecord>
    <SimpleAllele AlleleID="619849" VariationID="631486">
      <GeneList>
        <Gene Symbol="MYOD1" FullName="myogenic differentiation 1" GeneID="4654" HGNC_ID="HGNC:7611" Source="submitted" RelationshipType="within single gene">
          <Location>
            <CytogeneticLocation>11p15.1</CytogeneticLocation>
            <SequenceLocation Assembly="GRCh38" AssemblyAccessionVersion="GCF_000001405.38" AssemblyStatus="current" Chr="11" Accession="NC_000011.10" start="17719571" stop="17722136" display_start="17719571" display_stop="17722136" Strand="+"/>
            <SequenceLocation Assembly="GRCh37" AssemblyAccessionVersion="GCF_000001405.25" AssemblyStatus="previous" Chr="11" Accession="NC_000011.9" start="17741109" stop="17743677" display_start="17741109" display_stop="17743677" Strand="+"/>
          </Location>
          <OMIM>159970</OMIM>
        </Gene>
      </GeneList>
      <Name>NM_002478.5(MYOD1):c.557dup (p.Arg188fs)</Name>
      <CanonicalSPDI>NC_000011.10:17720334:CCCCC:CCCCCC</CanonicalSPDI>
      <VariantType>Duplication</VariantType>
      <Location>
        <CytogeneticLocation>11p15.1</CytogeneticLocation>
        <SequenceLocation Assembly="GRCh38" AssemblyAccessionVersion="GCF_000001405.38" forDisplay="true" AssemblyStatus="current" Chr="11" Accession="NC_000011.10" start="17720334" stop="17720335" display_start="17720334" display_stop="17720335" variantLength="1" positionVCF="17720334" referenceAlleleVCF="G" alternateAlleleVCF="GC"/>
        <SequenceLocation Assembly="GRCh37" AssemblyAccessionVersion="GCF_000001405.25" AssemblyStatus="previous" Chr="11" Accession="NC_000011.9" start="17741881" stop="17741882" display_start="17741881" display_stop="17741882" variantLength="1" positionVCF="17741881" referenceAlleleVCF="G" alternateAlleleVCF="GC"/>
      </Location>
      <ProteinChange>R188fs</ProteinChange>
      <HGVSlist>
        <HGVS Assembly="GRCh38" Type="genomic, top-level">
          <NucleotideExpression sequenceAccessionVersion="NC_000011.10" sequenceAccession="NC_000011" sequenceVersion="10" change="g.17720339dup" Assembly="GRCh38">
            <Expression>NC_000011.10:g.17720339dup</Expression>
          </NucleotideExpression>
        </HGVS>
        <HGVS Assembly="GRCh37" Type="genomic, top-level">
          <NucleotideExpression sequenceAccessionVersion="NC_000011.9" sequenceAccession="NC_000011" sequenceVersion="9" change="g.17741886dup" Assembly="GRCh37">
            <Expression>NC_000011.9:g.17741886dup</Expression>
          </NucleotideExpression>
        </HGVS>
        <HGVS Type="coding">
          <NucleotideExpression sequenceAccessionVersion="NM_002478.5" sequenceAccession="NM_002478" sequenceVersion="5" change="c.557dup" MANESelect="true">
            <Expression>NM_002478.5:c.557dup</Expression>
          </NucleotideExpression>
          <ProteinExpression sequenceAccessionVersion="NP_002469.2" sequenceAccession="NP_002469" sequenceVersion="2" change="p.Arg188fs" singleLetterProteinChange="R188fs">
            <Expression>NP_002469.2:p.Arg188fs</Expression>
          </ProteinExpression>
          <MolecularConsequence ID="SO:0001589" Type="frameshift variant" DB="SO"/>
        </HGVS>
      </HGVSlist>
      <XRefList>
        <XRef ID="CA915947975" DB="ClinGen"/>
        <XRef Type="Allelic variant" ID="159970.0003" DB="OMIM"/>
        <XRef Type="rs" ID="1179926739" DB="dbSNP"/>
      </XRefList>
    </SimpleAllele>
    <RCVList>
      <RCVAccession Title="NM_002478.5(MYOD1):c.557dup (p.Arg188fs) AND multiple conditions" Accession="RCV000855714" Version="5">
        <ClassifiedConditionList TraitSetID="47258">
          <ClassifiedCondition DB="MedGen" ID="C5779613">Arthrogryposis multiplex congenita</ClassifiedCondition>
          <ClassifiedCondition DB="MedGen" ID="C4551952">Autosomal dominant centronuclear myopathy</ClassifiedCondition>
        </ClassifiedConditionList>
        <RCVClassifications>
          <GermlineClassification>
            <ReviewStatus>criteria provided, single submitter</ReviewStatus>
            <Description DateLastEvaluated="2019-05-13" SubmissionCount="1">Pathogenic</Description>
          </GermlineClassification>
        </RCVClassifications>
      </RCVAccession>
      <RCVAccession Title="NM_002478.5(MYOD1):c.557dup (p.Arg188fs) AND Myopathy, congenital, with diaphragmatic defects, respiratory insufficiency, and dysmorphic facies" Accession="RCV001253807" Version="3">
        <ClassifiedConditionList TraitSetID="56095">
          <ClassifiedCondition DB="MedGen" ID="C5436530">Myopathy, congenital, with diaphragmatic defects, respiratory insufficiency, and dysmorphic facies</ClassifiedCondition>
        </ClassifiedConditionList>
        <RCVClassifications>
          <GermlineClassification>
            <ReviewStatus>no assertion criteria provided</ReviewStatus>
            <Description DateLastEvaluated="2024-07-16" SubmissionCount="1">Pathogenic</Description>
          </GermlineClassification>
        </RCVClassifications>
      </RCVAccession>
    </RCVList>
    <Classifications>
      <GermlineClassification DateLastEvaluated="2019-05-13" NumberOfSubmissions="2" NumberOfSubmitters="2" DateCreated="2019-11-16" MostRecentSubmission="2025-08-03">
        <ReviewStatus>criteria provided, single submitter</ReviewStatus>
        <Description>Pathogenic</Description>
        <Explanation DataSource="ClinVar" Type="public">Pathogenic (1)</Explanation>
        <Citation Type="general">
          <ID Source="PubMed">31260566</ID>
        </Citation>
        <ConditionList>
          <TraitSet ID="47258" Type="TraitChoice" ContributesToAggregateClassification="true">
            <Trait ID="5591" Type="Disease">
              <Name>
                <ElementValue Type="Preferred">Autosomal dominant centronuclear myopathy</ElementValue>
                <XRef ID="MONDO:0008048" DB="MONDO"/>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Myopathy, centronuclear, 3</ElementValue>
                <XRef ID="7727093" DB="NCBI for submitter"/>
              </Name>
              <Name>
                <ElementValue Type="Alternate">MYOTUBULAR MYOPATHY, AUTOSOMAL DOMINANT</ElementValue>
                <XRef Type="MIM" ID="160150" DB="OMIM"/>
              </Name>
              <Symbol>
                <ElementValue Type="Alternate">CNM1</ElementValue>
                <XRef Type="MIM" ID="160150" DB="OMIM"/>
              </Symbol>
              <AttributeSet>
                <Attribute Type="GARD id" integerValue="12719"/>
                <XRef ID="12719" DB="Office of Rare Diseases"/>
              </AttributeSet>
              <Citation Type="Translational/Evidence-based" Abbrev="EuroGenetest, 2012">
                <ID Source="PubMed">22617344</ID>
              </Citation>
              <XRef ID="169189" DB="Orphanet"/>
              <XRef ID="C4551952" DB="MedGen"/>
              <XRef ID="D020914" DB="MeSH"/>
              <XRef ID="MONDO:0008048" DB="MONDO"/>
              <XRef Type="MIM" ID="160150" DB="OMIM"/>
            </Trait>
            <Trait ID="23332" Type="Finding">
              <Name>
                <ElementValue Type="Preferred">Arthrogryposis multiplex congenita</ElementValue>
                <XRef ID="HP:0002804" DB="Human Phenotype Ontology"/>
                <XRef ID="MONDO:0015168" DB="MONDO"/>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Congenital multiple arthrogryposis</ElementValue>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Fibrous ankylosis of multiple joints</ElementValue>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Congenital arthromyodysplasia</ElementValue>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Myodystrophia fetalis deformans</ElementValue>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Otto syndrome</ElementValue>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Rocher-Sheldon syndrome</ElementValue>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Rossi syndrome</ElementValue>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Guerin-Stern syndrome</ElementValue>
              </Name>
              <Name>
                <ElementValue Type="Alternate">Guérin-Stern syndrome</ElementValue>
              </Name>
              <Symbol>
                <ElementValue Type="Preferred">AMC</ElementValue>
              </Symbol>
              <AttributeSet>
                <Attribute Type="GARD id" integerValue="777"/>
                <XRef ID="777" DB="Office of Rare Diseases"/>
              </AttributeSet>
              <XRef ID="1037" DB="Orphanet"/>
              <XRef ID="C5779613" DB="MedGen"/>
              <XRef ID="D001176" DB="MeSH"/>
              <XRef ID="MONDO:0015168" DB="MONDO"/>
              <XRef Type="Phenotypic series" ID="PS617468" DB="OMIM"/>
              <XRef Type="primary" ID="HP:0002804" DB="Human Phenotype Ontology"/>
              <XRef Type="secondary" ID="HP:0001389" DB="Human Phenotype Ontology"/>
              <XRef Type="secondary" ID="HP:0001390" DB="Human Phenotype Ontology"/>
              <XRef Type="secondary" ID="HP:0002759" DB="Human Phenotype Ontology"/>
              <XRef Type="secondary" ID="HP:0005188" DB="Human Phenotype Ontology"/>
              <XRef Type="secondary" ID="HP:0005663" DB="Human Phenotype Ontology"/>
              <XRef Type="secondary" ID="HP:0005809" DB="Human Phenotype Ontology"/>
              <XRef Type="secondary" ID="HP:0005859" DB="Human Phenotype Ontology"/>
            </Trait>
          </TraitSet>
          <TraitSet ID="56095" Type="Disease" ContributesToAggregateClassification="false">
            <Trait ID="53892" Type="Disease">
              <Name>
                <ElementValue Type="Alternate">MYOPATHY, CONGENITAL, DUE TO MYOD1 DEFICIENCY</ElementValue>
                <XRef Type="MIM" ID="618975" DB="OMIM"/>
              </Name>
              <Name>
                <ElementValue Type="Alternate">CONGENITAL MYOPATHY 17</ElementValue>
                <XRef Type="MIM" ID="618975" DB="OMIM"/>
                <XRef Type="Allelic variant" ID="159970.0003" DB="OMIM"/>
                <XRef Type="Allelic variant" ID="159970.0001" DB="OMIM"/>
                <XRef Type="Allelic variant" ID="159970.0002" DB="OMIM"/>
              </Name>
              <Name>
                <ElementValue Type="Preferred">Myopathy, congenital, with diaphragmatic defects, respiratory insufficiency, and dysmorphic facies</ElementValue>
                <XRef ID="MONDO:0033548" DB="MONDO"/>
              </Name>
              <Symbol>
                <ElementValue Type="Alternate">CMYO17</ElementValue>
                <XRef Type="MIM" ID="618975" DB="OMIM"/>
              </Symbol>
              <Symbol>
                <ElementValue Type="Alternate">MYODRIF</ElementValue>
                <XRef Type="MIM" ID="618975" DB="OMIM"/>
              </Symbol>
              <AttributeSet>
                <Attribute Type="GARD id" integerValue="25807"/>
                <XRef ID="25807" DB="Office of Rare Diseases"/>
              </AttributeSet>
              <XRef ID="C5436530" DB="MedGen"/>
              <XRef ID="MONDO:0033548" DB="MONDO"/>
              <XRef Type="MIM" ID="618975" DB="OMIM"/>
            </Trait>
          </TraitSet>
        </ConditionList>
      </GermlineClassification>
    </Classifications>
    <ClinicalAssertionList>
      <ClinicalAssertion ID="1789219" SubmissionDate="2019-05-20" ContributesToAggregateClassification="true" DateLastUpdated="2025-08-03" DateCreated="2019-11-16">
        <ClinVarSubmissionID localKey="SUB5611124" submittedAssembly="GRCh37" title="SUB5611124"/>
        <ClinVarAccession Accession="SCV000902434" DateUpdated="2025-08-03" DateCreated="2019-11-16" Type="SCV" Version="3" SubmitterName="Kasturba Medical College, Manipal, Kasturba Medical College, Manipal, Manipal Academy of Higher Education, Manipal, India" OrgID="505991" OrganizationCategory="laboratory" OrgAbbreviation="KMC-MAHE"/>
        <RecordStatus>current</RecordStatus>
        <Classification DateLastEvaluated="2019-05-13">
          <ReviewStatus>criteria provided, single submitter</ReviewStatus>
          <GermlineClassification>Pathogenic</GermlineClassification>
          <Comment Type="public">The novel variant, c.557dup (p.Arg188ProfsTer90) results in a frameshift and thus premature termination of the transcript. This variant was not present in population databases like 1000 Genome project, Genome Aggregation Database (gnomAD; http://gnomad.broadinstitute.org/) and in our in-house WES database of 538 Indians. Balletic loss of function variants in MYOD1 were reported previously by Watson at al (2016) and Lopes et al (2018) in three neonates with severe form of disease and an eight years old girl with a milder form of disease respectively.</Comment>
        </Classification>
        <Assertion>variation to disease</Assertion>
        <AttributeSet>
          <Attribute Type="ModeOfInheritance">Autosomal recessive inheritance</Attribute>
        </AttributeSet>
        <AttributeSet>
          <Attribute Type="AssertionMethod">ACMG Guidelines, 2015</Attribute>
          <Citation Type="general">
            <ID Source="pmc">4544753</ID>
          </Citation>
        </AttributeSet>
        <ObservedInList>
          <ObservedIn>
            <Sample>
              <Origin>germline</Origin>
              <Ethnicity>Asian</Ethnicity>
              <GeographicOrigin>India</GeographicOrigin>
              <Species TaxonomyId="9606">human</Species>
              <Age Type="minimum" age_unit="years">0</Age>
              <Age Type="maximum" age_unit="years">9</Age>
              <AffectedStatus>yes</AffectedStatus>
              <Sex>female</Sex>
            </Sample>
            <Method>
              <MethodType>clinical testing</MethodType>
            </Method>
            <ObservedData>
              <Attribute Type="Homozygote" integerValue="1"/>
            </ObservedData>
            <TraitSet Type="Finding">
              <Trait ClinicalFeaturesAffectedStatus="present" Type="Finding">
                <XRef DB="HP" ID="HP:0003198"/>
              </Trait>
              <Trait ClinicalFeaturesAffectedStatus="present" Type="Finding">
                <XRef DB="HP" ID="HP:0005684"/>
              </Trait>
            </TraitSet>
            <Comment Type="public">"loss_of_function_variant" was previously submitted as the functional consequence for NM_002478.4:c.557dup, but without providing the result of a functional assay.</Comment>
          </ObservedIn>
        </ObservedInList>
        <SimpleAllele>
          <GeneList>
            <Gene Symbol="MYOD1">
              <Name>myogenic differentiation 1</Name>
            </Gene>
          </GeneList>
          <VariantType>Variation</VariantType>
          <Location>
            <GeneLocation>NM_002478.4: exon 1</GeneLocation>
          </Location>
          <AttributeSet>
            <Attribute Type="HGVS">NM_002478.4:c.557dup</Attribute>
          </AttributeSet>
        </SimpleAllele>
        <TraitSet Type="TraitChoice">
          <Trait Type="Disease">
            <Name>
              <ElementValue Type="Preferred">Myopathy, centronuclear, 1</ElementValue>
            </Name>
            <XRef DB="MeSH" ID="D020914"/>
          </Trait>
          <Trait Type="Disease">
            <Name>
              <ElementValue Type="Preferred">Arthrogryposis multiplex congenita</ElementValue>
            </Name>
            <XRef DB="MeSH" ID="D001176"/>
          </Trait>
        </TraitSet>
        <SubmissionNameList>
          <SubmissionName>SUB5611124</SubmissionName>
        </SubmissionNameList>
      </ClinicalAssertion>
      <ClinicalAssertion ID="2822002" SubmissionDate="2020-08-13" ContributesToAggregateClassification="false" DateLastUpdated="2024-07-23" DateCreated="2020-08-17">
        <ClinVarSubmissionID localKey="159970.0003_CONGENITAL MYOPATHY 17" title="MYOD1, 1-BP DUP, NT557_CONGENITAL MYOPATHY 17"/>
        <ClinVarAccession Accession="SCV001429680" DateUpdated="2024-07-23" DateCreated="2020-08-17" Type="SCV" Version="3" SubmitterName="OMIM" OrgID="3" OrganizationCategory="resource"/>
        <RecordStatus>current</RecordStatus>
        <Classification DateLastEvaluated="2024-07-16">
          <ReviewStatus>no assertion criteria provided</ReviewStatus>
          <GermlineClassification>Pathogenic</GermlineClassification>
        </Classification>
        <Assertion>variation to disease</Assertion>
        <ObservedInList>
          <ObservedIn>
            <Sample>
              <Origin>germline</Origin>
              <Species>human</Species>
              <AffectedStatus>not provided</AffectedStatus>
            </Sample>
            <Method>
              <MethodType>literature only</MethodType>
            </Method>
            <ObservedData>
              <Attribute Type="Description">In an 18-month-old girl, born of consanguineous Indian parents, with congenital myopathy-17 (CMYO17; 618975), Shukla et al. (2019) identified a homozygous 1-bp duplication (c.557dup, NM_002478.4) in exon 1 of the MYOD1 gene, resulting in a frameshift and premature termination (Arg188ProfsTer90). The mutation, which was found by whole-exome sequencing, segregated with the disorder in the family. A similarly affected older brother died at age 2 years but no DNA studies were performed. The variant was not present in the 1000 Genomes Project or gnomAD databases or in an in-house exome database of 538 Indians. Functional studies of the variant and studies of patient cells were not performed.</Attribute>
              <Citation>
                <ID Source="PubMed">31260566</ID>
              </Citation>
              <XRef DB="OMIM" ID="618975" Type="MIM"/>
            </ObservedData>
          </ObservedIn>
        </ObservedInList>
        <SimpleAllele>
          <GeneList>
            <Gene Symbol="MYOD1"/>
          </GeneList>
          <Name>MYOD1, 1-BP DUP, NT557</Name>
          <VariantType>Variation</VariantType>
          <OtherNameList>
            <Name Type="NonHGVS">1-BP DUP, NT557</Name>
          </OtherNameList>
          <XRefList>
            <XRef DB="OMIM" ID="159970.0003" Type="Allelic variant"/>
          </XRefList>
        </SimpleAllele>
        <TraitSet Type="Disease">
          <Trait Type="Disease">
            <Name>
              <ElementValue Type="Preferred">CONGENITAL MYOPATHY 17</ElementValue>
            </Name>
          </Trait>
        </TraitSet>
      </ClinicalAssertion>
    </ClinicalAssertionList>
    <TraitMappingList>
      <TraitMapping ClinicalAssertionID="1789219" TraitType="Finding" MappingType="XRef" MappingValue="HP:0003198" MappingRef="HP">
        <MedGen CUI="C0026848" Name="Myopathy"/>
      </TraitMapping>
      <TraitMapping ClinicalAssertionID="1789219" TraitType="Finding" MappingType="XRef" MappingValue="HP:0005684" MappingRef="HP">
        <MedGen CUI="C0265213" Name="Distal arthrogryposis"/>
      </TraitMapping>
      <TraitMapping ClinicalAssertionID="1789219" TraitType="Disease" MappingType="Name" MappingValue="Myopathy, centronuclear, 1" MappingRef="Preferred">
        <MedGen CUI="C4551952" Name="Autosomal dominant centronuclear myopathy"/>
      </TraitMapping>
      <TraitMapping ClinicalAssertionID="1789219" TraitType="Disease" MappingType="Name" MappingValue="Arthrogryposis multiplex congenita" MappingRef="Preferred">
        <MedGen CUI="C5779613" Name="Arthrogryposis multiplex congenita"/>
      </TraitMapping>
      <TraitMapping ClinicalAssertionID="2822002" TraitType="Disease" MappingType="Name" MappingValue="CONGENITAL MYOPATHY 17" MappingRef="Preferred">
        <MedGen CUI="C5436530" Name="Myopathy, congenital, with diaphragmatic defects, respiratory insufficiency, and dysmorphic facies"/>
      </TraitMapping>
    </TraitMappingList>
  </ClassifiedRecord>
</VariationArchive>
</ClinVarResult-Set>