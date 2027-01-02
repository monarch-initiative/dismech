---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2027-01-01T22:37:24.319250'
end_time: '2027-01-01T22:37:31.469856'
duration_seconds: 7.15
template_file: templates/disease_pathophysiology_research_asta.md
template_sha: "f7329650955bb21ea272b1af717bf581fb46c355"
template_variables:
  disease_name: Autoinflammation and PLCG2-Associated Antibody Deficiency and Immune
    Dysregulation
  mondo_id: MONDO:0013944
  category: Mendelian
  causal_genes: PLCG2
  omim_id: OMIM:614878
  synonyms: APLAID
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    query_char_limit: 500
    paper_limit: 50
    snippet_limit: 20
    snippet_paper_limit: 50
    restrict_snippets_to_papers: false
    paper_fields: title,abstract,authors,year,url,venue,journal,tldr,publicationDate,citationCount,influentialCitationCount,externalIds
    publication_date_range: ''
    venues: ''
    inserted_before: ''
citation_count: 19
reference_validation:
  total_references: 34
  verified: 32
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.059
  relevance_assessed: 32
  on_topic: 11
  unresolved_references:
  - PMID:37656781
  - DOI:10.1186/s12969-019-0313-x
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 0
  verified: 0
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

Pathophysiology and clinical mechanisms of Autoinflammation and PLCG2-Associated Antibody Deficiency and Immune Dysregulation. Core disease mechanisms, molecular and cellular pathways, involved genes and proteins, relevant metabolites or drugs, affected cell types and anatomical structures, disease progression, major clinical phenotypes and complications, and treatment-relevant mechanism papers.

## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

# Asta Literature Retrieval: Pathophysiology and clinical mechanisms of Autoinflammation and PLCG2-Associated Antibody Deficiency and Immune Dysre...

This report is retrieval-only and is generated directly from Asta results.

- Papers retrieved: 19
- Snippets retrieved: 20

## Relevant Papers

### [1] Identification association of drug-disease by using functional gene module for breast cancer
- Authors: Li-Da Zhu, Fuxi Zhu
- Year: 2015
- Venue: BMC Medical Genomics
- URL: https://www.semanticscholar.org/paper/93dadd2c549cf18f915fbd03515710fb68186546
- DOI: 10.1186/1755-8794-8-S2-S3
- PMID: 26045063
- PMCID: 4460962
- Citations: 7
- Summary: This work introduces a novel method to identify repositioned drug for breast cancer by integrating the breast cancer survival data with the drug sensitivity information and is able to filter 4 FDA approved drugs and identify 2 breast cancer drugs among 4 known breast cancer therapeutic drug in total.
- Evidence snippets:
  - Snippet 1 (score: 0.578)
    > However, due to the limitation of the level of gene expression profiles among the above works, the molecular mechanism of diseases still remains unknown. Recently, some studies suppose that cellular components belonging to the same topological, functional or disease module have a high likelihood of being involved in similar diseases [9,10]. Thus one can start with identifying the gene modules that associate with the topological, functional and disease. The gene modules here is defined by the group of genes that annotated by biological process or cellular component or molecular function terms in Gene Ontology [11,12]. There are several studies proposed to characterize different disease modules. The investigation on drug action of the gene modules had shown effective results. Li et al., by using Gene Ontology, defined the Gene Ontology Module (GOM) and investigated the disease's biological mechanism, and then successfully identified several repositioned drugs by using the similarity of GOM [13]. Xia et al. used Gene Ontology Term to define the miRNA target gene's function in various disease, and used it to predict several potential treatments [14]. Since the prognosis studies were also sampled by high throughput gene expression profiles, in this work we present how to make use of this kind of clinical prognosis data and initiate the mutual gene modules to investigate drug repositioning for the treatment of breast cancer. The definition of the mutual gene module of disease is based on the Gene Ontology Cellular Component Terms and Gene Ontology Biological Process Term. We selected the gene modules that have significant association with tumor progression by applying t-test in multiple prognostic clinical trials. In the meanwhile, we define a sensitivity module of drugs to interrogate the mechanism of drug actions. The sensitivity module for each anti-cancer drug (in total 140) is generated by integrating the sensitivity data (e.g. GI 50 ) from the Developmental Therapeutic Program (DTP http://dtp.nci.nih.gov/) database. Combining with the prognosis modules and drug sensitivity modules, a repositioning framework for breast cancer is built. As a result, we have identified 12 compounds related to breast cancer. Interestingly, Not only could they help in treatment, but some of them could also have caused the disease.

### [2] 10th Congress of International Society of Systemic Auto-Inflammatory Diseases (ISSAID)
- Authors: ZY Akkaya, C. Guler, A. Çetinkaya, Z. Taşkıran, Engin Yilmaz et al.
- Year: 2019
- Venue: Pediatric Rheumatology Online Journal
- URL: https://www.semanticscholar.org/paper/cb339624d49c014437912ee7c559098d9fc5ff55
- DOI: 10.1186/s12969-019-0313-x
- PMCID: 7103907
- Citations: 28
- Summary: New MVK mutant mouse avatars of mevalonate kinase deficiency mimic the underlying defect in protein prenylation in patients Marcia A. Munoz Pediatric Rheumatology 2019, 17(Suppl 1):O01.
- Evidence snippets:
  - Snippet 1 (score: 0.565)
    > Introduction: Systemic autoinflammatory diseases (SAID) are highly heterogeneous monogenic or multifactorial conditions whose onset is secondary to deregulation of mechanisms controlling the immune innate response. Molecular analysis is able to provide a definitive diagnosis in some patients with inherited SAID, but the results can be inconclusive. Bioinformatics can facilitate matching of phenotypically similar patients to enable gene discovery and the detection of new biomarkers. However, to allow efficient data exchange between clinicians and laboratories standardized clinical descriptions are necessary. Data structures such as the Human Phenotype Ontology (HPO) and disease ontologies such as the OrphaNet Rare Disease Ontology (ORDO) aim to provide standardized vocabularies of phenotypic abnormalities in human diseases, and can be used for this purpose. However, there are still crucial gaps in HPO and ORDO for SAID.
    > Objectives: A directed re-evaluation and correction of SAID-specific HPO and ORDO terms and ontology structures, as well as addition of new terms to enableuse of HPO in clinical practice. Methods: In a 2-day workshop geneticists, medical doctors and bioinformaticians started to systematically re-evaluateSAID HPO and ORDO ontology terms, and re-annotate diseases. To continue this process, a working group was formed that will use textmining from references from an international textbook on autoinflammation, and the Eurofever dataset to further optimizeand reevaluate SAID HPO.
    > Results: So far, we have collected changes regarding the classification of autoinflammatory diseases to be submitted to ORDO. These include new disease terms such as "Autoinflammatory diseases without immunodeficiency"; and "NLRP3-associated autoinflammatory disease", an umbrella term encompassing Muckle-Wells syndrome, CINCA, and Familial cold urticaria syndrome. So far, we have revised six sub-branches of the HPO to include a more accurate representation of autoinflammation-associated phenotypes, such as "increased inflammatory response", "abnormality of temperature" and "tissue ischemia". Moreover, we have successfully re-annotated 13 diseases

### [3] Inferring novel disease indications for known drugs by semantically linking drug action and disease mechanism relationships
- Authors: Xiaoyan A. Qu, R. Gudivada, A. Jegga, E. Neumann, B. Aronow
- Year: 2009
- Venue: BMC Bioinformatics
- URL: https://www.semanticscholar.org/paper/2a5840df71741b73911c60943dbaf1b16f6dbf37
- DOI: 10.1186/1471-2105-10-S5-S4
- PMID: 19426461
- PMCID: 2679404
- Citations: 71
- Influential citations: 2
- Summary: A Disease-Drug Correlation Ontology (DDCO) is designed that integrates multiple ontologies, controlled vocabularies, and data schemas and interlinks these with diverse datasets extracted from pharmacological and biological domains and highlights critical directions to follow that will enable translational pharmacotherapeutic research.
- Evidence snippets:
  - Snippet 1 (score: 0.557)
    > They belong to a semantic type called "Natural Phenomenon or Process" which is not however semantically related to either the semantic type of "Clinical_Drug" or "Pharmacologic_Substance". Thus, at least one of the challenges in linking these terms in an ontology to enable reasoning is to provide connector relationships that facilitates domain representation, in this case principles of drug action. In this work, we have designed three key subdomains in the DDCO and created relevant knowledge components in each subdomain: 1) Pharmacological subdomain: focusing on defining concepts around drug and compound with classes such as Mechanism_of_Action, Chemical_Substance, Manufactured_Object, Therapeutic_Category, Structure_ Classification, Pharmacologic_Property, etc. 2) Phenomical subdomain: focusing on defining concepts and relations for disease and its associated clinical features and including classes such as Disease_or_Syndrome, Clinical_Property, Clinical_Finding, Phenotype_Trait, Diagnosis, Etiology, etc. 3) Biological subdomain: focusing on defining biological entities, events, and mechanisms, including key components such as BioEntity, Molecular_Basis, BioProcess, Molecular_Interaction, and BioEvent, etc. Among these domains, components from biological subdomain, such as pathway, gene, molecular phenotype and function, serve as key bridge for connecting components from other two subdomains (see Figure 1).
    > Next, we examined existing resources and selected biomedical knowledge components required to formally represent concepts in the DDCO architecture. The knowledge resources used for DDCO construction included the following major ontologies, vocabularies, and terminologies:
  - Snippet 2 (score: 0.547)
    > Our goal is to devise a drug-and disease-centric knowledge framework that could serve both data integration and knowledge exploration and exploitation needs. The ontology was designed with high-level of granularity and aims to reuse knowledge components whenever possible. Therefore, the first step for our ontology development effort was to construct the upper level ontology that included the basic hierarchical relations required for connecting pharmacological, clinical, and biological domains. As much as possible we used UMLS Semantic Network elements [8] to construct a scaffold for DDCO. Although UMLS Semantic Network contain a set of broad semantic types and permissible relationships among these types, with respect to disease mechanism and therapeutic agent modeling, the UMLS Semantic Network can sometimes seem to have knowledge "gaps" and difficult to follow organization [9]. For example, pertaining to therapeutic agents, the semantic type of "Pharmacologic_Substance" has only a single child term (e.g. "Antibiotic") whereas "Molecular Mechanisms of Pharmacologic Action", "Pharmacologic Actions", and "Chemical Actions and Uses", are concept instances that are not represented as semantic types. They belong to a semantic type called "Natural Phenomenon or Process" which is not however semantically related to either the semantic type of "Clinical_Drug" or "Pharmacologic_Substance". Thus, at least one of the challenges in linking these terms in an ontology to enable reasoning is to provide connector relationships that facilitates domain representation, in this case principles of drug action.

### [4] Editorial: biological ontologies and semantic biology
- Authors: John M. Hancock
- Year: 2014
- Venue: Frontiers in Genetics
- URL: https://www.semanticscholar.org/paper/149a90f709a99e762720c32c2b35af5280325d21
- DOI: 10.3389/fgene.2014.00018
- PMID: 24550936
- PMCID: 3912459
- Citations: 6
- Summary: The Special Topic in Biological Ontologies and Semantic Biology brings together papers in this broad area—which spans computer science, computational biology and bioinformatics—providing a platform for strengthening what is still a new and underappreciated area of research.
- Evidence snippets:
  - Snippet 1 (score: 0.552)
    > Amongst others things, this allows linkage of anatomical structures across species, allowing inferences of homology and comparison of features such as gene and protein expression across species.
    > Another cross-species ontology, and one that complements work on anatomy, is described by Giudicelli and Lefranc (2012). They provide an update on the IMGT-Ontology which is an ontology of immunogenetics and immunoinformatics used in the international ImMunoGeneTics information sys-tem® (http://www.imgt.org). The IMGT-Ontology describes a range of immunogenetics concepts (immunoglobulins or antibodies, T cell receptors, major histocompatibility (MH) proteins of humans and other vertebrates, proteins of the immunoglobulin superfamily and MH superfamily, related proteins of the immune system of vertebrates and invertebrates, therapeutic monoclonal antibodies, fusion proteins for immune applications, and composite proteins for clinical applications).
    > A key problem for semantic biology is linking data on phenotypic measurements between model organisms, used to understand human disease, and clinical observations made in humans. This has been an active area of research in recent years (Hancock et al., 2009;Schofield et al., 2010). Shimoyama et al. (2012) make an important contribution to this area by describing a set of ontologies used to describe clinical measurements, measurement methods and experimental conditions for traits common to rat and man (and, by extension, in other mammalian model systems such as mouse and, potentially, more distantly related species). These measurements are similar to those used in large-scale phenotyping experiments (Hancock and Gates, 2011) so that this ontology system provides a potentially valuable mechanism for the study of genotype-phenotype relations in mammals.
    > Going beyond the underlying ontological structures used to describe biological data Imam et al. (2012) describe an integrated set of ontologies used within the Neuroscience Information Framework (www.neuinfo.org/), which describe major domains in neuroscience, including diseases, brain anatomy, cell types, sub-cellular anatomy, small molecules, techniques, and resource descriptors.

### [5] AutoCore: A network-based definition of the core module of human autoimmunity and autoinflammation
- Authors: Julia Guthrie, S. Bal, S. Lombardo, Felix Müller, C. Sin et al.
- Year: 2023
- Venue: Science Advances
- URL: https://www.semanticscholar.org/paper/d74c498fd2c4b878ec675879613680abf33abaa8
- DOI: 10.1126/sciadv.adg6375
- PMID: 37656781
- PMCID: 10848965
- Citations: 19
- Summary: This study used a network-based approach for integrating a set of 186 inborn errors of immunity with predominant autoimmunity/autoinflammation into a comprehensive map of human immune dysregulation, which is termed “AutoCore,” which is located centrally within the interactome of all protein-protein interactions.
- Evidence snippets:
  - Snippet 1 (score: 0.550)
    > Last, we performed hierarchical clustering on the resulting gene-based enrichment matrix. Our analyses resulted in 25 modules, 19 of which contain known disease genes (Fig. 3B; fig. S3, D and E; and file S7) and therefore can be interpreted as disease endotypes. These disease endotypes therefore represent subclusters of monogenic autoimmunity and autoinflammation defined by physical molecular connections, as well as molecular and functional similarity.
    > We found that these disease endotypes are phenotypically cohesive, i.e., diseases represented within a particular endotype are significantly more phenotypically similar based on Human Phenotype Ontology (HPO) terms (40) than expected by chance (fig. S3F). Moreover, we found that diseases contained in a particular Auto-Core endotype were phenotypically as similar as diseases within the same IUIS clinical subgroup (fig. S3G). In addition, we found that less specific disease phenotypes and broader clinical subgroups such as combined immunodeficiency or immune dysregulation are often spread across several different endotypes, whereas more specific disease phenotypes and clinical groups (e.g., complement deficiencies) tend to reside in only a few or even a single submodule (five and eight subclusters compared to three, respectively; fig. S3, H  to J). The correlation between the specificity of a particular clinical term and the degree of localization within the endotypes highlights the efficacy of our network-based approach for pinning down common molecular mechanisms. We can further annotate the molecular mechanisms and pathways represented by the different endotypes to contextualize the contained disease genes and thus extend our understanding of underlying mechanisms of autoimmunity/autoinflammation. We found that the endotypes represent distinct cellular processes and states (fig. S4, A and B, and file S8).

### [6] A Semantic Framework Supporting Multilayer Networks Analysis for Rare Diseases
- Authors: N. Capuano, P. Foggia, L. Greco, Pierluigi Ritrovato
- Year: 2022
- Venue: Int. J. Semantic Web Inf. Syst.
- URL: https://www.semanticscholar.org/paper/d329b8511c77eb36099cde43f5cf2faaa8283653
- DOI: 10.4018/ijswis.297141
- Citations: 5
- Summary: A linked data approach, based on the formalism of multilayer networks, able to integrate and harmonize biomedical information from multiple sources into a single dense network covering different aspects on Neuroendocrine Neoplasms (NENs).
- Evidence snippets:
  - Snippet 1 (score: 0.543)
    > It captures relationships between the following main classes: clinical entities (diseases, groups of disorders, syndromes, etc.), epidemiology (annual incidence, cases/ families etc.), genetic material (genes with proteins product, non-coding RNA, etc.), geography (diffusion in countries), and inheritance (autosomal dominant, autosomal recessive, etc.). It includes a multi-hierarchical thesaurus consisting of more than 7,000 entries and 4,000 synonyms (Vasant, et al., 2014).
    > The Disease Ontology (DO) provides consistent, reusable, and sustainable descriptions of human disease terms, phenotype characteristics and disease concepts. DO terms are well defined and use references to established terminologies including NCIT and the Unified Medical Language System (UMLS) thesaurus (Bodenreider, 2004). DO includes concepts representing types of diseases, anatomical entities, cells, phenotypes, symptoms associated with anatomical areas, inheritance patterns, and transmission processes. It currently includes more than 10,000 terms (Schriml, et al., 2012).
    > The Mondo Disease Ontology (MONDO) is a semi-automatically constructed ontology aimed at harmonizing disease definitions across different data sources (including NCIT, ORDO and DO) to address the lack of unified disease terminology. Its ontological scheme provides a hierarchical structure that can be used to classify diseases. It provides the representation of various concepts that identify the disease (acute, degenerative, etc.), its characteristics (rare or common, syndromic, or isolated, etc.), and its relative susceptibility (e.g., inheritance).
    > The Gene Ontology (GO), part of the larger Open Biomedical Ontologies (OBO) project, aims to develop and maintain a controlled vocabulary (including more than 40,000 terms) for describing genes and gene products in all species. It consists of three domains: cellular components (describes the parts of a cell, or its extracellular environment, where a gene product is active), molecular functions (describes the elementary activities of a gene product at the molecular level, such as ligand or catalysis), and biological processes (describes the biological molecular operations or events to which a gene or gene product contributes).

### [7] Disease Ontology 2015 update: an expanded and updated database of human diseases for linking biomedical knowledge through disease data
- Authors: W. Kibbe, C. Arze, V. Felix, Elvira Mitraka, Evan E. Bolton et al.
- Year: 2014
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/d71926c313b8810af60fd632946202f462e1c9da
- DOI: 10.1093/nar/gku1011
- PMID: 25348409
- PMCID: 4383880
- Citations: 576
- Influential citations: 20
- Summary: The current version of the Human Disease Ontology (DO), a biomedical resource of standardized common and rare disease concepts with stable identifiers organized by disease etiology, is moving to a multi-editor model utilizing Protégé to curate DO in web ontology language.
- Evidence snippets:
  - Snippet 1 (score: 0.542)
    > Human disease data is a cornerstone of biomedical research for identifying drug targets, connecting genetic variations to phenotypes, understanding molecular pathways relevant to novel treatments and coupling clinical care and biomedical research (1,2). Consequently, across the multitude of biomedical resources there is a significant need for a standardized representation of human disease to map disease concepts across resources, to connect gene variation to phenotypes and drug targets and to support development of computational tools that will enable robust data analysis and integration (3,4). Defining a biomedical domain within the context of an ontology creates a rigorous knowledge backbone for the annotation of biomedical data through defined concepts connected by specified relations (5,6). Ontologies with their clearly-defined and well-structured descriptions are vital tools for the effective application of 'omic' information through computational approaches.
    > The Human Disease Ontology (Figure 1) (7) (DO, http://www.disease-ontology.org) is a community driven standards-based ontology that is focused on representing common and rare disease concepts captured across biomedical resources with the mission of providing a disease D1072 Nucleic Acids Research, 2015, Vol. 43, Database issue interface between data resources through ongoing support (term review and integration) of disease terminology needs. The DO project has had a significant impact on the development of biomedical resources, as evidenced by the body of 95 Google Scholar citations to DO's 2012 NAR paper (7).
    > The Human DO includes only concepts of disease and by design is meant to be a disease-focused scaffold for associating additional facts about disease. DO does not include progression (early, late, metastasis, stages) or manifestations (transient, acute, chronic) of disease as part of the definition of disease. DO does not intentionally include compound disease terms (those describing the combination of two disease terms) such as glaucoma associated with pupillary block, rather these diseases are represented by two distinct disease terms. DO integrates disease concepts from ICD-9, the National Cancer Institute (NCI) Thesaurus (8), SNOMED-CT (10) and MeSH (https://www. nlm.nih.gov/mesh/MBrowser.html)

### [8] The Xenopus phenotype ontology: bridging model organism phenotype data to human health and development
- Authors: M. Fisher, E. Segerdell, N. Matentzoglu, Mardi J. Nenni, Joshua D. Fortriede et al.
- Year: 2021
- Venue: BMC Bioinformatics
- URL: https://www.semanticscholar.org/paper/f29f60a4c3183ccbcc18354c4ec5ca418e26b5e9
- DOI: 10.1186/s12859-022-04636-8
- PMID: 35317743
- PMCID: 8939077
- Citations: 8
- Summary: The Xenopus phenotype ontology (XPO) is presented to annotate phenotypic data from experiments in Xenopus, one of the major vertebrate model organisms used to study gene function in development and disease.
- Evidence snippets:
  - Snippet 1 (score: 0.541)
    > Laboratory organisms, such as frogs, mice, fish, fruit flies and worms are essential to investigate conserved gene function and model human development, homeostasis and disease. In order for the experimental results in hundreds of thousands of published animal model papers to be computer readable, amenable to computational analysis and interrelated across species, the data must be curated using ontologies of controlled vocabulary describing genes, gene products, molecular and biological processes, anatomy, and phenotypes. Ontologies codify semantic relationships between biological concepts and are essential because natural language descriptions in publications are too variable, organism specific and cumbersome to be machine processed efficiently [1].
    > When biomedical ontologies initially began to proliferate the Open Biomedical Ontologies (OBO) consortium established a set of principles for ontology development to improve accessibility, specificity, and interoperability [2]. Curating with ontologies allows data from two papers using different phrases or synonyms to describe the same structure or phenotype (e.g. enlarged heart versus cardiac hypertrophy) to be annotated using the same ontology term and ID number. For a computer, the two experiments both use the same ID number and therefore contain data on the same anatomical structure. Ontologies also define the relationships between terms -for example the 'heart' is a part of the 'cardiovascular system' which also has its own unique ID number, thus papers on different parts of the cardiovascular system can be mapped to each other by a computer using this 'part_of' relationship ID. Ontologies can store many such relationships along with synonyms and cross-reference IDs to other ontologies, such as cellular components in an anatomy ontology being cross referenced to the equivalent Cell Component term in the Gene Ontology (GO) (RRID:SCR_002811) [3]. By curating data from thousands of publications with interconnected ontologies it is possible to build a web of knowledge that can be subjected to statistical and computational analyses. In the context of disease modeling, ontologies make it possible, in principle, to connect genotype and phenotype data from experiments in animal models with an understanding of pathological mechanisms associated with an orthologous human condition.

### [9] Developing a Knowledge Graph for Pharmacokinetic Natural Product-Drug Interactions
- Authors: Sanya Bathla Taneja, T. Callahan, M. Paine, S. Kane-Gill, H. Kilicoglu et al.
- Year: 2022
- Venue: Journal of biomedical informatics
- URL: https://www.semanticscholar.org/paper/9c99c796c4ffb0f8db8956402b603dcc24bc96e7
- DOI: 10.1016/j.jbi.2023.104341
- PMID: 36933632
- PMCID: 10150409
- Citations: 44
- Summary: NP-KG is the first KG to integrate biomedical ontologies with full texts of the scientific literature focused on natural products and demonstrates the application of NP-KG to identify known pharmacokinetic interactions between natural products and pharmaceutical drugs mediated by drug metabolizing enzymes and transporters.
- Evidence snippets:
  - Snippet 1 (score: 0.541)
    > Entities from the OBO Foundry ontologies (diseases from Mondo Disease Ontology [25]; phenotypes from Human Phenotype Ontology [26]; anatomical entities from Uber Anatomy Ontology [27]; biological processes, cellular components, and molecular functions from Gene Ontology [28]; proteins from Human Protein Ontology [29]; pathways from Pathway Ontology [30]; chemicals from ChEBI ontology [22]; genes and variants from Sequence Ontology [31]; and cells from Cell Ontology [32] and Cell Line Ontology [33]) and linked data sources were integrated in the KG with the PheKnowLator workflow.
    > In addition to the ontologies and data sources originally included in the PheKnowLator workflow [34], we extended the workflow to include the Ontology of Adverse Events [35] and data from the following drug data sources in the ontology-grounded KG:
    > • Drug Interaction Knowledge Base (DIKB) (v2017) [36,37]: evidence of enzyme substrates and inhibition, including in vitro information, drug label statements, and results from randomized clinical trials. To simplify the knowledge representation, only the positive evidence present in DIKB was included in the KG.
    > • Drug Central database (v2017) [38]: in vitro evidence of enzyme inhibition, drug-transporter interactions, drug-bacteria interactions, and enzyme and transporter substrates.
    > • FDA Drug Interaction database (v2017) [39]: in vitro and clinical evidence of enzyme and transporter substrates and inhibitors. We included all data where the reported fold change in area under the receiver operating characteristic curve of the drug substrate for an enzyme or transporter is at least 2-fold in the presence of a purported inhibitor drug. This cut-off was chosen because it represents strong positive evidence of a clinically measurable pharmacokinetic mechanism (i.e., the primary drug clearance pathway involves a specific enzyme or transporter that can be inhibited by a drug to a clinically measurable extent).
    > The 2017 versions of the above databases were included to enable time-slicing in the KG. The timeslicing approach for KG evaluation splits the graph to predict chronologically later links.

### [10] The Epilepsy Ontology: a community-based ontology tailored for semantic interoperability and text mining
- Authors: Astghik Sargsyan, P. Wegner, S. Gebel, Abish Kaladharan, Priya Sethumadhavan et al.
- Year: 2022
- Venue: Bioinformatics Advances
- URL: https://www.semanticscholar.org/paper/c58a62870afea6e3de2baf221ce80bbdca940ab6
- DOI: 10.1093/bioadv/vbad033
- PMID: 37016683
- PMCID: 10067149
- Citations: 7
- Summary: The presented ontology is designed to enable better interconnection between scientific community members in the epilepsy domain and is intended to be used for data management and text mining purposes.
- Evidence snippets:
  - Snippet 1 (score: 0.540)
    > The ontology's structure was designed to be accessible for all users. Concepts, as well as the major classes added from the ILAE classification, were classified using the BFO 2.0 higher-order classes for proper interoperability. Multiple clinical and nonclinical sources were parsed in order to gather knowledge from epilepsy-related domains, resulting in an ontology which consists of 1879 classes and 28 151 axioms (2171 declaration axioms, 2219 logical axioms). From the clinical domain, diagnoses, clinical screening tests and treatment-related concepts were collected and added to the EPIO. Etiological, biological mechanisms, anatomical, cellular and molecular causes and effects, and preclinical disease models comprise the nonclinical epilepsy information in the ontology.
    > For retrieval of contextual information, we used the semantic search engine https://neuro.scaiview.com/, a repository that contains more than 5 million research articles with 4 million articles annotated with EPIO. The repository also contains Ontologies and Terminologies that describe other types of diseases [Alzheimer's Disease Ontology (ADON), Human Disease Ontology (DOID), Schizophrenia Ontology (SCHIZO)], (neuro-)biological and medical expressions [Medical Subject Headings (MESH), the neuro names ontology (NN)], brain regions [the brain region cell ontology (BRCT), the FMA curated brain regions ontology (FMA)], pathways and cellular processes [the PTS pathway dictionary (PTS)], genes [HUGO Gene Nomenclature Committee (HUGO)] and compounds (DrugBank). In the analysis, terms were ordered by Kullback-Leibler divergence (REF), an information-based measure of the inequality of probability distributions.
    > The ontology discussed in the article acts as the semantic layer for the Text Mining-based knowledge discovery software, SCAIview (https://www.scai.fraunhofer.de/en/business-research-areas/bioinfor matics/products/scaiview.html) (Malhotra et al., 2015).

### [11] Disease association study of Autoimmune and autoinflammatory diseases by integrating multi-modal data and hierarchical ontologies
- Authors: Axian Liu, Y. Su, Jin-Wei Zhu, Yuan-yuan Li
- Year: 2025
- Venue: Frontiers in Immunology
- URL: https://www.semanticscholar.org/paper/fadb29b6bcbaf41852e78ae9ce8899cd72eb9ae8
- DOI: 10.3389/fimmu.2025.1575490
- PMID: 40534874
- PMCID: 12174166
- Citations: 3
- Summary: Focusing on 10 highly concerning AIIDs, such as Behçet’s disease and Systemic lupus erythematosus, this work provides insights into the information flow from genetic susceptibilities to transcriptional dysregulation, alteration in immune microenvironment, and clinical phenotypes, and thus the mechanisms underlying comorbidity.
- Evidence snippets:
  - Snippet 1 (score: 0.540)
    > Background Autoimmune and autoinflammatory diseases (AIIDs) are characterized by significant heterogeneity and comorbidities, complicating their mechanisms and classification. Disease associations studies, or diseasome, facilitate the exploration of disease mechanisms and development of novel therapeutic strategies. However, the diseasome for AIIDs is still in its infancy. To address this gap, we developed a novel framework that utilizes multi-modal data and biomedical ontologies to explore AIID associations. Methods We curated disease terms from Mondo/DO/MeSH/ICD, and three specialized AIID knowledge bases, creating an integrated repository of 484 autoimmune diseases (ADs), 110 autoinflammatory diseases (AIDs), and 284 associated diseases. By leveraging genetic, transcriptomic (bulk and single-cell), and phenotypic data, we built multi-layered AIID association networks and an integrated network supported by cross-scale evidence. Our ontology-aware disease similarity (OADS) strategy incorporates not only multi-modal data, but also continuous biomedical ontologies. Results Network modularity analysis identified 10 robust disease communities and their representative phenotypes and dysfunctional pathways. Focusing on 10 highly concerning AIIDs, such as Behçet’s disease and Systemic lupus erythematosus, we provide insights into the information flow from genetic susceptibilities to transcriptional dysregulation, alteration in immune microenvironment, and clinical phenotypes, and thus the mechanisms underlying comorbidity. For instance, in systemic sclerosis and psoriasis, dysregulated genes like CCL2 and CCR7 contribute to fibroblast activation and the infiltration of CD4+ T and NK cells through IL-17 signaling pathway, PPAR signaling pathway, leading to skin involvement and arthritis. Conclusion These findings enhance our understanding of AIID pathogenesis, improving disease classification and supporting drug repurposing and targeted therapy development.

### [12] Case Report: de novo in-frame deletion in PLCG2 gene: a case report of B-cell lymphopenia, pulmonary bullae, and cutis laxa
- Authors: Xiao-Qi Wu, J. Zhang, M. Shen
- Year: 2025
- Venue: Frontiers in Immunology
- URL: https://www.semanticscholar.org/paper/cacaa70a8f5a63f4fbf0e9d11752f90982e7b337
- DOI: 10.3389/fimmu.2025.1556372
- PMID: 40170866
- PMCID: 11959379
- Citations: 2
- Summary: A 25-year-old man with B-cell lymphopenia, pulmonary bullae, recurrent sinopulmonary infections, and cutis laxa but without cold-induced urticaria is reported, and anti-nuclear antibodies were negative.
- Evidence snippets:
  - Snippet 1 (score: 0.538)
    > Autoinflammation and PLCG2-associated antibody deficiency and immune dysregulation (APLAID) is a rare autoinflammatory disorder caused by PLCG2 gene variants. PLCg2 is a pleiotropic signaling molecule that controls cellular responses in many hematopoietic cells, including B lymphocytes and natural killer (NK) cells (1). PLCg2 can hydrolyze the substrate phosphatidylinositol 4,5-bisphosphate (PIP2) to generate diacylglycerol (DAG) and inositol 1,4,5-trisphosphate (IP3). IP3 functions as a second messenger to increase the intracellular calcium concentration, inducing downstream cell activities (2)(3)(4). Pathogenic variants the PLCG2 gene can cause PLCG2-associated antibody deficiency and immune dysregulation (PLAID) or APLAID (5)(6)(7). Both are rare disorders inherited in an autosomal dominant pattern. Notably, their pathogenesis, along with clinical phenotypes and genotypes, are still being investigated.
    > Here, we report a rare case of APLAID that manifested primarily as pulmonary bullae and cutis laxa, with a de novo and novel in-frame deletion in the PLCG2 gene.

### [13] Development of an Ontology for Periodontitis
- Authors: Asami Suzuki, Takako Takai-Igarashi, J. Nakaya, Hiroshi Tanaka
- Year: 2015
- Venue: Journal of Biomedical Semantics
- URL: https://www.semanticscholar.org/paper/860771f7b12bf76f8fff7e583c98b39ef68bd657
- DOI: 10.1186/s13326-015-0028-y
- PMID: 26140188
- PMCID: 4488034
- Citations: 10
- Summary: This is the first open biomedical ontology of periodontitis capable of providing a foundation for an ontology-based model of aspects of molecular biology and pathological processes related to periodontitis, as well as its relations with systemic diseases.
- Evidence snippets:
  - Snippet 1 (score: 0.534)
    > Biological high throughput analysis generates huge amounts of biomedical data that can be used for investigating disease mechanisms, and semantic technologies are therefore expected to contribute to the effective use of these data. Many biomedical ontologies such as the Gene Ontology (GO), the Disease Ontology (DO), the Ontology for General Medical Science (OGMS), the Human Disease Ontology (DOID) and the Infectious Disease Ontology (IDO) have been developed to provide support for sophisticated biomedical information systems [1,2]. These ontologies are providing a means for the consistent representation of scientific data and the domain entities made possible by these data [3].
    > Disease has been one of the major targets for ontology development. The Unified Medical Language System (UMLS) [4] and the Medical Subject Headings (MeSH) , a source vocabulary included in UMLS, [5] are long established thesauri that explicate numerous medical terms. For many decades, the World Health Organization has provided International Classification of Diseases (ICD) [6]. Terminologies and ontologies in biology and medicine have also been reviewed by Freitas et al. [7]. Meanwhile, large-scale genomic projects, including the SNP consortium [8], the ENCODE project [9], the NIH Knockout Mouse Project [10], the Welcome Trust Case Control Consortium [11], and the 1000 Genome Project [12], have tried to catalogue comprehensive relationships between genes and diseases. These data collections require the development of ontologies that integrate genes with clinical outcomes [13][14][15][16][17][18][19][20]. Masci et al. created comprehensive definitions of dendritic cells in order to distinguish many derivatives of dendritic cells according to the progression of immune responses [20]. Mungall et al. investigated ontological mapping of mutation phenotypes/ diseases across species [14]. Rubin et al. integrated existing ontologies for neuronal connectivity in order to explicate abnormalities of neuronal diseases systematically [16].

### [14] The similarity of inherited diseases (II): clinical and biological similarity between the phenotypic series
- Authors: A. Gamba, M. Salmona, L. Cantu', G. Bazzoni
- Year: 2020
- Venue: BMC Medical Genomics
- URL: https://www.semanticscholar.org/paper/2b6c7702e78f66a7d07991c00ec72361955bd42f
- DOI: 10.1186/s12920-020-00793-y
- Summary: Like the individual diseases, the phenotypic series too are clinically and biologically similar to each other, and different modalities of correlation between the clinical manifestations and the biological features of the inherited diseases are unveiled.
- Evidence snippets:
  - Snippet 1 (score: 0.532)
    > A 'multi-level' study of disease (D), i.e., from the clinical level (of systems and organs) to the biological level (of cells and molecules), offers a reasonable chance of better understanding the underlying mechanisms of D. This type of study has become more feasible than in the past thanks to the availability of comprehensive and detailed databases. For instance, Human Phenotype Ontology (HPO) enlists the disease phenotypes (DP), i.e., the symptoms and signs of the D [1], while Disease Ontology (DO) classifies the D in clinical and anatomical categories [2]. Online Mendelian Inheritance in Man (OMIM) provides information on the D and the mutated genes [3], while Gene Ontology (GO) annotates the biological characteristics of the corresponding gene products [4].
    > While the multi-level study of individual D is undoubtedly interesting, a comprehensive study of all the molecularly-defined D should facilitate the identification of recurrent biological mechanisms that may become dysfunctional in molecularly dissimilar (albeit clinically similar) D. An attractive hypothesis is that mutations in different disease gene products (DGP) interfere with the same biological mechanism and therefore result in clinically similar DP. This is supported by the frequent clinical similarity even among D that are caused by mutations in biochemically unrelated genes [5]. For this analysis, we employed a very useful feature of the OMIM database [3], the 'Phenotypic Series' (PS); these are subsets of clinically similar D (see Additional file 1 for an explanation of the terms). In the first part of the study, 1we analyzed the similarity of D belonging to the same PS (intra-PS similarity). Then here, in the second part, we analyze the similarity among the PS themselves (inter-PS similarity).
    > Among the tools available for this analysis, we used networks, because they serve to study D at different levels of complexity, thus conceptually linking the clinical manifestations of the D with its molecular determinants [6][7][8].

### [15] The similarity of inherited diseases (II): clinical and biological similarity between the phenotypic series
- Authors: A. Gamba, M. Salmona, L. Cantu', G. Bazzoni
- Year: 2020
- Venue: BMC Medical Genomics
- URL: https://www.semanticscholar.org/paper/02b43a24a3c28d3d63ceabd223905e200d517f15
- DOI: 10.1186/s12920-020-00793-y
- PMID: 32972400
- PMCID: 7513283
- Citations: 3
- Summary: Like the individual diseases, the phenotypic series too are clinically and biologically similar to each other, and different modalities of correlation between the clinical manifestations and the biological features of the inherited diseases are unveiled.
- Evidence snippets:
  - Snippet 1 (score: 0.531)
    > A 'multi-level' study of disease (D), i.e., from the clinical level (of systems and organs) to the biological level (of cells and molecules), offers a reasonable chance of better understanding the underlying mechanisms of D. This type of study has become more feasible than in the past thanks to the availability of comprehensive and detailed databases. For instance, Human Phenotype Ontology (HPO) enlists the disease phenotypes (DP), i.e., the symptoms and signs of the D [1], while Disease Ontology (DO) classifies the D in clinical and anatomical categories [2]. Online Mendelian Inheritance in Man (OMIM) provides information on the D and the mutated genes [3], while Gene Ontology (GO) annotates the biological characteristics of the corresponding gene products [4].
    > While the multi-level study of individual D is undoubtedly interesting, a comprehensive study of all the molecularly-defined D should facilitate the identification of recurrent biological mechanisms that may become dysfunctional in molecularly dissimilar (albeit clinically similar) D. An attractive hypothesis is that mutations in different disease gene products (DGP) interfere with the same biological mechanism and therefore result in clinically similar DP. This is supported by the frequent clinical similarity even among D that are caused by mutations in biochemically unrelated genes [5]. For this analysis, we employed a very useful feature of the OMIM database [3], the 'Phenotypic Series' (PS); these are subsets of clinically similar D (see Additional file 1 for an explanation of the terms). In the first part of the study, 1we analyzed the similarity of D belonging to the same PS (intra-PS similarity). Then here, in the second part, we analyze the similarity among the PS themselves (inter-PS similarity).
    > Among the tools available for this analysis, we used networks, because they serve to study D at different levels of complexity, thus conceptually linking the clinical manifestations of the D with its molecular determinants [6][7][8].

### [16] Modelling kidney disease using ontology: insights from the Kidney Precision Medicine Project
- Authors: E. Ong, Lucy Lu Wang, J. Schaub, J. O'Toole, B. Steck et al.
- Year: 2020
- Venue: Nature reviews. Nephrology
- URL: https://www.semanticscholar.org/paper/1bb4744e9466ee19a60332bfa1e5993c2f1db113
- DOI: 10.1038/s41581-020-00335-w
- PMID: 32939051
- PMCID: 8012202
- Citations: 70
- Influential citations: 1
- Summary: An introduction to ontologies is provided, including those developed by the Kidney Precision Medicine Project, describing how these will be used to improve the annotation of kidney-relevant data, eventually leading to new definitions of kidney disease in support of precision medicine.
- Evidence snippets:
  - Snippet 1 (score: 0.530)
    > As mentioned already, the aim of these new ontologies is to support kidney disease research. As illustrated by the examples below, ontologies have the potential to enhance our understanding of kidney disease by enabling deep phenotyping of kidney disease tissue, allowing us to identify new classifications and subclassifications of common kidney diseases and previously unrecognized relationships between clinical, anatomical, pathological and molecular phenotypes.
    > For instance, the current clinical approach to diagnose kidney disease is based on patient demographics, medical history of past and present illnesses, physical examination and laboratory tests. One of the first goals of clinical evaluation is to establish a cause of kidney disease. While nephrologists often use their clinical judgement to infer the cause of kidney disease from the patient's medical history, laboratory values and other clinical features, a kidney biopsy sample is sometimes necessary to establish the underlying cause of kidney disease. Biopsy samples are routinely evaluated with standard histopathological approaches, including light microscopy with specialized staining, immunofluorescence microscopy and electron microscopy. The incorporation of molecular features captured by high-throughput evaluation of kidney biopsy samples is not currently the standard of care. Combining these molecular features with the standard clinical, laboratory and pathology data through the use of ontologies may reveal previously unrecognized subtypes of kidney diseases. Transcriptomic, proteomic and metabolomic data can also be integrated to redefine the classification or categorization of kidney disease and identify driver cell types and potential therapeutic targets 50 .
    > Cell type-specific gene, protein and metabolite expression profiles translate into cell type-specific functions that regulate the functions of tissues, organs and, finally, whole organisms. Although cell ontologies allow the characterization of pathways that underlie cellular physiology from molecular profiles, the integration of cell physiology with kidney physiology and pathophysiology, as well as whole body function, requires an integrated ontology that spans multiple levels. For example, the COL4A3 gene has an integral role in the organization of the glomerular basement membrane, which is critical for the proper filtration barrier function of the kidney.

### [17] An integrated pathway interaction network for the combination of four effective compounds from ShengMai preparations in the treatment of cardio-cerebral ischemic diseases
- Authors: Fang Li, Yan-Ni Lv, Yi-sha Tan, K. Shen, K. Zhai et al.
- Year: 2015
- Venue: Acta Pharmacologica Sinica
- URL: https://www.semanticscholar.org/paper/a987dc83b628feb1db6bc3a7bf06fb0a51b43d16
- DOI: 10.1038/aps.2015.70
- PMID: 26456587
- PMCID: 4635328
- Citations: 26
- Influential citations: 1
- Summary: NF-κB signaling pathway, oxidative stress pathway and cytokine network pathway are mainly responsible for the therapeutic actions of SMXZF against cardio-cerebral ischemic diseases.
- Evidence snippets:
  - Snippet 1 (score: 0.523)
    > The entire biological network would be unstable in an unhealthy state when the key targets are extracted from the network. Alternatively, the unhealthy state would be returned to normal when multiple key proteins targeted in the network.
    > Gene ontology has been widely accepted as the ontology for designating structural controlled vocabulary terms to describe gene products in any organism. The vocabulary terms are used as attributes of genes in databases from a wide variety of species and facilitate computational queries across species. Gene ontology consists of three separate ontologies to describe the attributes of gene products or gene product groups. Molecular function describes what a gene product does at the biochemical level and biological process refers to a biological objective to which a gene product contributes, while cellular component refers to the place in the cell where a gene product is found. The three annotation levels were all consistent with signaling pathways involved in the functional annotation clusters, which were all associated with the NF-κB complex and the interleukin receptor contained in the pathway clusters. This also verified the validity of the signaling pathway clusters and illuminated the action mechanism from the perspective of gene ontology.
    > The association between target proteins and other diseases was also discussed. The pharmacological functions of TCMs are more widespread than those of western drugs. TCMs play a role not only in the treatment of diseases but also in the regulation of other closely related complicating diseases. The identified key proteins are also related to other diseases. The gene expression of interleukin 1 beta was investigated in a transgenic mouse model of the inflammatory process and its efficacy as an anti-inflammatory drug was evaluated in vivo [45] . Toll-like receptor-4 was determined to be a cellular sentinel for acute renal damage by targeting the intracellular pathways [46] . Anti-inflammatory cytokines interleukin 4 and interleukin 10 play roles in the neurodegenerative process of Creutzfeldt-Jakob disease [47] .
    > In this study, network pharmacology was applied to investigate the combination of four bioactive ingredients derived from ShengMai preparations to allow us to understand the underlying molecular mechanisms from the active chemical, biological pathways, target proteins, and disease networks perspectives. Certainly, our approach has some limitations.

### [18] Cellular models in autoinflammatory disease research
- Authors: B. Şen, B. Balcı-Peynircioğlu
- Year: 2024
- Venue: Clinical & Translational Immunology
- URL: https://www.semanticscholar.org/paper/ce9d205576664300387ea813ccb72b3116fe2d3e
- DOI: 10.1002/cti2.1481
- PMID: 38213819
- PMCID: 10784111
- Citations: 3
- Summary: This review discusses the three cellular models used in autoinflammatory disease research, their strengths and weaknesses, and their applications to inform future research in the field.
- Evidence snippets:
  - Snippet 1 (score: 0.520)
    > Systemic autoinflammatory diseases (SAIDs) are a diverse group of chronic disorders characterised by antibody-independent recurrent or persistent inflammation that affects multiple organ systems. 1 The term encompasses various clinical entities caused by the dysregulation of any pathway involved in the inflammatory response; as such a mechanistic classification system is useful in categorising SAIDs. 2 Major categories of SAIDs are (1) inflammasomopathies and other IL-1 family conditions, (2) Type I interferonopathies and (3) diseases of NF-?B and/or aberrant TNF activity, although autoinflammatory conditions that cannot be classified into these categories have also been defined.Autoinflammation can also coexist with autoimmunity and immune deficiencies as a manifestation of immune dysregulation. 3Many autoinflammatory diseases are rare hereditary monogenic disorders that mainly affect the paediatric age group.Systemic autoinflammatory diseases are caused by the activation of the innate branch of the immune system, a rapid-acting host defence mechanism operating through pattern recognition receptors in cellular components such as neutrophils, macrophages and natural killer cells.This system produces a fast but nonspecific response to a wide variety of pathogenic insults, in contrast to adaptive immunity where antigenspecific activation results in the production of specific antibodies via B-lymphocytes or T-lymphocyte mediated cytotoxicity.The humoral and cellular components of innate immunity mediate inflammation, the key pathogenetic process in SAID.Inflammation is a complexly regulated defensive response that can involve multiple cell/tissue types and organ systems (Figure 1). 4 As a result of this complexity, the number of diseases categorised as SAIDs has steadily increased since the term was coined. 5dentifying the molecular mechanisms of autoinflammatory diseases helps to uncover the various intricacies of inflammation regulation, aiding in our understanding of innate immune mechanisms in both health and disease.
    > Numerous in vitro modelling approaches have been employed in the field of autoinflammatory disease research (Table 1).

### [19] Multilayer concept of autoimmune mechanisms and manifestations in inborn errors of immunity: Relevance for precision therapy.
- Authors: M. Seidel, F. Hauck
- Year: 2024
- Venue: The Journal of allergy and clinical immunology
- URL: https://www.semanticscholar.org/paper/ee26c635d26efa47be9191ca2c4a4598e7fcc91c
- DOI: 10.1016/j.jaci.2023.12.022
- PMID: 38185417
- Citations: 19
- Summary: The multilayer concept of autoimmune mechanisms and manifestations in IEI will facilitate research design and provide clinical guidance on the use of precision medicine irrespective of the data depth available in each health care scenario.
- Evidence snippets:
  - Snippet 1 (score: 0.518)
    > Autoimmunity in inborn errors of immunity (IEI) has a multifactorial pathogenesis and develops upon a genetic predisposition in conjunction with gene regulation, environmental modifiers, and infectious triggers. Based on incremental data availability due to up-front application of omics-technologies, a more granular and dynamic view of mechanisms and manifestations is warranted. Here we present a comprehensive novel concept of autoimmunity in IEI that considers multiple layers of interdependent elements and connects 101 causative genes or deletions according to the quality of the allelic variants with 47 molecular pathways and 22 immune effector mechanisms. Furthermore, we list 50 resulting manifestations together with the corresponding human phenotype ontology (HPO) terms and review the types and frequencies of the most relevant clinical presentations. Together, this concept, i), extends the historical anatomical view of central versus peripheral tolerance towards multiple interdependent mechanisms of immune tolerance, ii), delineates the mechanisms underlying the protean clinical manifestations, and thereby, iii), points towards the most suitable precision therapy for autoimmunity in IEI. The multilayer concept of autoimmune mechanisms and manifestations in IEI will facilitate research design and provide clinical guidance on the use of precision medicine irrespective of the data depth available in each health care scenario.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 32 |
| On topic | 11 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:37656781` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1186/s12969-019-0313-x` (1 mention) - Identifier did not resolve to a record

## Term Validation

No ontology term identifiers were found in this report.