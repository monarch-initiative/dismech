---
provider: asta
model: Asta Scientific Corpus Retrieval
cached: false
start_time: '2026-12-25T06:19:37.968386'
end_time: '2026-12-25T06:19:46.602792'
duration_seconds: 8.63
template_file: templates/disease_pathophysiology_research_asta.md
template_sha: "f7329650955bb21ea272b1af717bf581fb46c355"
template_variables:
  disease_name: ITGA7-Related Congenital Muscular Dystrophy
  mondo_id: MONDO:0013177
  category: Mendelian
  causal_genes: ITGA7
  omim_id: OMIM:613204
  synonyms: ITGA7 congenital muscular dystrophy; congenital muscular dystrophy caused
    by mutation in ITGA7; congenital muscular dystrophy with ITGA7 deficiency; congenital
    muscular dystrophy with integrin alpha-7 deficiency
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
citation_count: 20
reference_validation:
  total_references: 37
  verified: 26
  not_found: 11
  unverifiable: 0
  confabulation_rate: 0.297
  relevance_assessed: 26
  on_topic: 10
  unresolved_references:
  - PMID:36933632
  - DOI:10.1186/s12859-019-3157-y
  - DOI:10.1098/rsfs.2012.0055
  - DOI:10.1093/bioadv/vbad033
  - DOI:10.4018/ijswis.297141
  - DOI:10.1186/s12859-022-04636-8
  - DOI:10.7815/ijorcs.26.2012.051
  - DOI:10.1016/j.jbi.2023.104341
  - DOI:10.1038/s41581-020-00335-w
  - DOI:10.1002/mus.27684
  - DOI:10.1155/2007/64628
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 3
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

Pathophysiology and clinical mechanisms of ITGA7-Related Congenital Muscular Dystrophy. Core disease mechanisms, molecular and cellular pathways, involved genes and proteins, relevant metabolites or drugs, affected cell types and anatomical structures, disease progression, major clinical phenotypes and complications, and treatment-relevant mechanism papers.

## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

# Asta Literature Retrieval: Pathophysiology and clinical mechanisms of ITGA7-Related Congenital Muscular Dystrophy. Core disease mechanisms, mole...

This report is retrieval-only and is generated directly from Asta results.

- Papers retrieved: 20
- Snippets retrieved: 20

## Relevant Papers

### [1] Inferring novel disease indications for known drugs by semantically linking drug action and disease mechanism relationships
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
  - Snippet 1 (score: 0.583)
    > They belong to a semantic type called "Natural Phenomenon or Process" which is not however semantically related to either the semantic type of "Clinical_Drug" or "Pharmacologic_Substance". Thus, at least one of the challenges in linking these terms in an ontology to enable reasoning is to provide connector relationships that facilitates domain representation, in this case principles of drug action. In this work, we have designed three key subdomains in the DDCO and created relevant knowledge components in each subdomain: 1) Pharmacological subdomain: focusing on defining concepts around drug and compound with classes such as Mechanism_of_Action, Chemical_Substance, Manufactured_Object, Therapeutic_Category, Structure_ Classification, Pharmacologic_Property, etc. 2) Phenomical subdomain: focusing on defining concepts and relations for disease and its associated clinical features and including classes such as Disease_or_Syndrome, Clinical_Property, Clinical_Finding, Phenotype_Trait, Diagnosis, Etiology, etc. 3) Biological subdomain: focusing on defining biological entities, events, and mechanisms, including key components such as BioEntity, Molecular_Basis, BioProcess, Molecular_Interaction, and BioEvent, etc. Among these domains, components from biological subdomain, such as pathway, gene, molecular phenotype and function, serve as key bridge for connecting components from other two subdomains (see Figure 1).
    > Next, we examined existing resources and selected biomedical knowledge components required to formally represent concepts in the DDCO architecture. The knowledge resources used for DDCO construction included the following major ontologies, vocabularies, and terminologies:

### [2] A Systematic Evaluation of Knowledge Graph Embeddings for Gene-Disease Association Prediction
- Authors: Catarina Canastra, Cátia Pesquita
- Year: 2025
- Venue: ArXiv
- URL: https://www.semanticscholar.org/paper/4c3baeb6bc745460f2133aa29860551fd9c626f7
- DOI: 10.48550/arXiv.2504.08445
- Citations: 2
- Influential citations: 1
- Summary: A novel framework for comparing the performance of link prediction versus node-pair classification tasks, analyses the performance of state of the art gene-disease association approaches, and compares the different order-based formalizations of gene-disease association prediction is introduced.
- Evidence snippets:
  - Snippet 1 (score: 0.573)
    > The Gene Ontology (GO) describes the universe of concepts associated with gene product functions and how these functions relate to each other. A gene product function corresponds to the protein and non-coding RNA molecules produced by genes. The GO describes a gene product in terms of biological processes, molecular function, and cellular function [47,48].
    > The Human Phenotype Ontology (HP) is a comprehensive biological and informatics resource for analyzing phenotypic abnormalities in human diseases. It organizes information into six independent sub-ontologies: phenotype abnormalities, clinical modifier, mode of inheritance, past medical history, blood group, and frequency of phenotypic abnormalities [49].
    > The Human Disease Ontology (DO) describes human diseases, their phenotypic characteristics, and related disease concepts within the medical vocabulary. It categorizes diseases into various types, including those caused by infectious agents, anatomical entities, cellular proliferation, mental health, metabolism, genetics, physical disorders, and syndromes [56].
    > We have downloaded the ontology files in OWL format from each ontology's official website to ensure the use of the latest curated version of the ontology. Each of these files contains the hierarchy of concepts, relations between concepts, and logical constraints.
    > For each ontology, we generate a corresponding annotation file that maps real-world entities -such as Entrez Gene ID (for genes) or UMLS CUI (for diseases) -to all ontology terms, represented as IRIs (Internationalized Resource Identifiers). In these files, the first column contains the entity ID, while the second column lists all matching ontology terms from that specific ontology. This mapping serves as a bridge between different ontologies when the same concepts share the same identifier, and allows the inclusion of specific gene-disease associations from external datasets.

### [3] PPR-SSM: personalized PageRank and semantic similarity measures for entity linking
- Authors: Andre Lamurias, Pedro Ruas, Francisco M. Couto
- Year: 2019
- Venue: BMC Bioinformatics
- URL: https://www.semanticscholar.org/paper/c25dcb86540bb452ace0a409c0b7abb0921465c3
- DOI: 10.1186/s12859-019-3157-y
- PMID: 31664891
- PMCID: 6819326
- Citations: 23
- Summary: PPR-SSM can be used to effectively link named entities to biomedical ontologies, namely chemical compounds, phenotypes, and gene-product localization and processes, by taking advantage of the semantic information contained in ontologies.
- Evidence snippets:
  - Snippet 1 (score: 0.572)
    > This ontology is curated by experts and updated monthly, while various sources are used to keep it as complete as possible, including user submissions. The HPO contains about 13k phenotypes and is focused on medically relevant phenotypes, and associating those phenotypes with diseases. This ontology is used in various applications that deal with clinical data. The GO is a structured representation for gene and gene product functions across many different organisms, like humans or bacteria, and is divided in three sub-ontologies as previously referred: Biological Process (BP) includes concepts describing biological pathways, for example, "cell death" (GO:0008219); Molecular Function (MF) includes concepts related with elemental functions such as "catalytic activity" (GO:0003824), being normally the "building blocks" of the biological pathways described by BP concepts; Cellular Component (CC) concepts refer to the place where above events occur, like "cytoplasm" (GO:0005737). The referred GO version includes 45,023 concepts, of which 29,699 belong to BP sub-ontology and 4,211 belong to CC sub-ontology. These ontologies tackle specific and complex areas of knowledge that benefit greatly from text mining methods.

### [4] Application of knowledge graphs in rare disease research
- Authors: Yi-Ran Fei, Hui-Zhe Ding, Shiyu Tong, Yi-Bo He, Wen-Yu Cai
- Year: 2026
- Venue: Frontiers in Public Health
- URL: https://www.semanticscholar.org/paper/16f3b993e50d492de0f14bdc57f50975888a3427
- DOI: 10.3389/fpubh.2026.1757612
- PMID: 41684391
- PMCID: 12891158
- Citations: 9
- Summary: This review explores the technical paradigms and applications of KGs throughout the rare disease workflow, and highlights the emerging integration of KGs with Large Language Models, particularly Retrieval-Augmented Generation (RAG), to improve interpretability and precision in medical decision-making.
- Evidence snippets:
  - Snippet 1 (score: 0.572)
    > The utility of KGs in the context of rare diseases is related to their underlying schema architecture, particularly the use of core ontologies. The Human Phenotype Ontology (HPO) supports the application of KGs in rare disease research by providing a standardized vocabulary for clinical phenotype description. Comprising over 12,000 standard terms, HPO enables the association of specific rare diseases with corresponding phenotypic abnormalities, thereby facilitating semantic alignment across different clinical data sources (8)(9)(10). This standardization supports computational algorithms based on phenotypic similarity, contributing to clinical diagnosis and genomic analysis.
    > KG construction also requires regulated disease classification systems and cross-domain terminology interoperability. The Orphanet Rare Disease Ontology (ORDO) serves as a reference for disease entity standardization, providing a classification system and unique identifiers for various rare diseases, which promotes interoperability with international standards such as the International Classification of Diseases (ICD) (11). To integrate different ontologies (e.g., HPO, ORDO) and biomedical concepts such as genes, proteins, and drugs, the Unified Medical Language System (UMLS) functions as a semantic pivot. Through its Concept Unique Identifiers (CUI), UMLS performs term mapping and data coordination across rare disease resources. This process helps mitigate difficulties in cross-database standardization to some extent, supporting the representation and fusion of rare disease knowledge (12). This collaborative framework of ontologies helps mitigate the sparsity and heterogeneity of rare disease data, supporting the reasoning capability and utility of KGs.

### [5] Disease Ontology 2015 update: an expanded and updated database of human diseases for linking biomedical knowledge through disease data
- Authors: W. Kibbe, C. Arze, V. Felix, Elvira Mitraka, Evan E. Bolton et al.
- Year: 2014
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/d71926c313b8810af60fd632946202f462e1c9da
- DOI: 10.1093/nar/gku1011
- PMID: 25348409
- PMCID: 4383880
- Citations: 575
- Influential citations: 20
- Summary: The current version of the Human Disease Ontology (DO), a biomedical resource of standardized common and rare disease concepts with stable identifiers organized by disease etiology, is moving to a multi-editor model utilizing Protégé to curate DO in web ontology language.
- Evidence snippets:
  - Snippet 1 (score: 0.566)
    > Human disease data is a cornerstone of biomedical research for identifying drug targets, connecting genetic variations to phenotypes, understanding molecular pathways relevant to novel treatments and coupling clinical care and biomedical research (1,2). Consequently, across the multitude of biomedical resources there is a significant need for a standardized representation of human disease to map disease concepts across resources, to connect gene variation to phenotypes and drug targets and to support development of computational tools that will enable robust data analysis and integration (3,4). Defining a biomedical domain within the context of an ontology creates a rigorous knowledge backbone for the annotation of biomedical data through defined concepts connected by specified relations (5,6). Ontologies with their clearly-defined and well-structured descriptions are vital tools for the effective application of 'omic' information through computational approaches.
    > The Human Disease Ontology (Figure 1) (7) (DO, http://www.disease-ontology.org) is a community driven standards-based ontology that is focused on representing common and rare disease concepts captured across biomedical resources with the mission of providing a disease D1072 Nucleic Acids Research, 2015, Vol. 43, Database issue interface between data resources through ongoing support (term review and integration) of disease terminology needs. The DO project has had a significant impact on the development of biomedical resources, as evidenced by the body of 95 Google Scholar citations to DO's 2012 NAR paper (7).
    > The Human DO includes only concepts of disease and by design is meant to be a disease-focused scaffold for associating additional facts about disease. DO does not include progression (early, late, metastasis, stages) or manifestations (transient, acute, chronic) of disease as part of the definition of disease. DO does not intentionally include compound disease terms (those describing the combination of two disease terms) such as glaucoma associated with pupillary block, rather these diseases are represented by two distinct disease terms. DO integrates disease concepts from ICD-9, the National Cancer Institute (NCI) Thesaurus (8), SNOMED-CT (10) and MeSH (https://www. nlm.nih.gov/mesh/MBrowser.html)

### [6] An integrative, translational approach to understanding rare and orphan genetically based diseases
- Authors: R. Hoehndorf, P. Schofield, G. Gkoutos
- Year: 2013
- Venue: Interface Focus
- URL: https://www.semanticscholar.org/paper/84639d2fc1cfab47bdabe78cb26c115fb70a9815
- DOI: 10.1098/rsfs.2012.0055
- PMID: 23853703
- PMCID: 3638468
- Citations: 21
- Influential citations: 1
- Summary: The approach can efficiently identify known candidate genes for genetic diseases in Orphanet and OMIM and is found to find evidence that mutations in the HIP1 gene might cause Bassoe syndrome, a rare disorder with unknown genetic aetiology.
- Evidence snippets:
  - Snippet 1 (score: 0.566)
    > diseases and orphan drugs, form two of the main information sources for phenotypic manifestations associated with human genetic disease.
    > To characterize phenotypes, model organism databases and disease information sources use controlled vocabularies, or ontologies, to provide standardized descriptions of phenotype observations. Ontologies in biology provide structured, controlled vocabularies of terms that can be used to annotate complex datasets [3], and a large number of phenotype ontologies have been developed in the context of clinical and biomedical research as well as for the annotation of mutant animal model phenotypes. Table 1 lists some of the major phenotype ontologies that are currently in use.
    > In order to integrate phenotypes across species, the Phenotype And Trait Ontology (PATO) was created as the key to a framework that allows the description and integration of quantitative and qualitative phenotype-related information across different levels of granularity (i.e. across scales reaching from the molecular level over the organizational levels of the organelle, cell, tissue and organ to the whole organism), different domains and species [18]. PATO allows for the description of phenotypes by combining qualities (such as colours, sizes, masses, lengths) with the entities of which they are a quality. These entities are either anatomical structures (represented in anatomy ontologies), biological processes, functions or cellular components (represented in the Gene Ontology (GO), and other biological entities (described, e.g. in the CellType Ontology). This allows PATO-based phenotype descriptions to be integrated across species, and several thousand PATO-based definitions of phenotype terms in major phenotype ontologies have already been created [19].
    > Recently, we have used these definitions to develop PhenomeNet, a phenotype-based system to prioritize candidate genes for diseases based on comparing the similarity between animal model phenotypes and human disease phenotypes [20]. PhenomeNet integrates phenotype vocabularies of multiple model organism species, and systematically compares the similarity of experimentally derived phenotypes from mutagenesis experiments with human disease phenotypes. PhenomeNet then computes the

### [7] Defining and identifying satellite cell-opathies within muscular dystrophies and myopathies
- Authors: M. Ganassi, F. Muntoni, P. Zammit
- Year: 2021
- Venue: Experimental Cell Research
- URL: https://www.semanticscholar.org/paper/ccd0f474043b033f39d27139940e2f8a7a3ee779
- DOI: 10.1016/j.yexcr.2021.112906
- PMID: 34740639
- PMCID: 8784828
- Citations: 62
- Influential citations: 2
- Summary: The effects on satellite cell function of pathogenic mutations in genes (myopathogenes) that associate with muscle disorders are explored, to evaluate clinical and muscle pathological hallmarks that define dysfunctional satellite cells.
- Evidence snippets:
  - Snippet 1 (score: 0.565)
    > Although muscular conditions vary in the pattern of Mendelian inheritance (Xlinked/Autosomal; dominant/recessive) and muscle groups affected, classification is mainly based on the age of onset and rate of progression; from congenital disorders evident at birth/during the first 6 months, to later-onset conditions, with some not even diagnosed until late adulthood [14,18]. It is crucial to determine genetic aetiology in such conditions, Our aim is to better define the contribution of satellite cell dysfunction to muscular dystrophies and myopathies. For such analysis, we selected the subset of 116 myopathogenes associated with four of the eight categories of muscle-specific conditions:
    > namely muscular dystrophies, congenital muscular dystrophies, congenital myopathies and distal myopathies [15]. First, we collected all Gene Ontologies containing 'satellite cell' to create the term 'Gene Ontologies Satellite Cells' (GOSC), which contained 30 annotated genes. We then describe the known muscular dystrophies/myopathies associated with mutation in any of these genes directly involved in satellite cell maintenance or function.
    > We also discuss muscle disorders that should be included in this category. This leads to

### [8] The Epilepsy Ontology: a community-based ontology tailored for semantic interoperability and text mining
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
  - Snippet 1 (score: 0.555)
    > The ontology's structure was designed to be accessible for all users. Concepts, as well as the major classes added from the ILAE classification, were classified using the BFO 2.0 higher-order classes for proper interoperability. Multiple clinical and nonclinical sources were parsed in order to gather knowledge from epilepsy-related domains, resulting in an ontology which consists of 1879 classes and 28 151 axioms (2171 declaration axioms, 2219 logical axioms). From the clinical domain, diagnoses, clinical screening tests and treatment-related concepts were collected and added to the EPIO. Etiological, biological mechanisms, anatomical, cellular and molecular causes and effects, and preclinical disease models comprise the nonclinical epilepsy information in the ontology.
    > For retrieval of contextual information, we used the semantic search engine https://neuro.scaiview.com/, a repository that contains more than 5 million research articles with 4 million articles annotated with EPIO. The repository also contains Ontologies and Terminologies that describe other types of diseases [Alzheimer's Disease Ontology (ADON), Human Disease Ontology (DOID), Schizophrenia Ontology (SCHIZO)], (neuro-)biological and medical expressions [Medical Subject Headings (MESH), the neuro names ontology (NN)], brain regions [the brain region cell ontology (BRCT), the FMA curated brain regions ontology (FMA)], pathways and cellular processes [the PTS pathway dictionary (PTS)], genes [HUGO Gene Nomenclature Committee (HUGO)] and compounds (DrugBank). In the analysis, terms were ordered by Kullback-Leibler divergence (REF), an information-based measure of the inequality of probability distributions.
    > The ontology discussed in the article acts as the semantic layer for the Text Mining-based knowledge discovery software, SCAIview (https://www.scai.fraunhofer.de/en/business-research-areas/bioinfor matics/products/scaiview.html) (Malhotra et al., 2015).

### [9] A Semantic Framework Supporting Multilayer Networks Analysis for Rare Diseases
- Authors: N. Capuano, P. Foggia, L. Greco, Pierluigi Ritrovato
- Year: 2022
- Venue: Int. J. Semantic Web Inf. Syst.
- URL: https://www.semanticscholar.org/paper/d329b8511c77eb36099cde43f5cf2faaa8283653
- DOI: 10.4018/ijswis.297141
- Citations: 5
- Summary: A linked data approach, based on the formalism of multilayer networks, able to integrate and harmonize biomedical information from multiple sources into a single dense network covering different aspects on Neuroendocrine Neoplasms (NENs).
- Evidence snippets:
  - Snippet 1 (score: 0.551)
    > It captures relationships between the following main classes: clinical entities (diseases, groups of disorders, syndromes, etc.), epidemiology (annual incidence, cases/ families etc.), genetic material (genes with proteins product, non-coding RNA, etc.), geography (diffusion in countries), and inheritance (autosomal dominant, autosomal recessive, etc.). It includes a multi-hierarchical thesaurus consisting of more than 7,000 entries and 4,000 synonyms (Vasant, et al., 2014).
    > The Disease Ontology (DO) provides consistent, reusable, and sustainable descriptions of human disease terms, phenotype characteristics and disease concepts. DO terms are well defined and use references to established terminologies including NCIT and the Unified Medical Language System (UMLS) thesaurus (Bodenreider, 2004). DO includes concepts representing types of diseases, anatomical entities, cells, phenotypes, symptoms associated with anatomical areas, inheritance patterns, and transmission processes. It currently includes more than 10,000 terms (Schriml, et al., 2012).
    > The Mondo Disease Ontology (MONDO) is a semi-automatically constructed ontology aimed at harmonizing disease definitions across different data sources (including NCIT, ORDO and DO) to address the lack of unified disease terminology. Its ontological scheme provides a hierarchical structure that can be used to classify diseases. It provides the representation of various concepts that identify the disease (acute, degenerative, etc.), its characteristics (rare or common, syndromic, or isolated, etc.), and its relative susceptibility (e.g., inheritance).
    > The Gene Ontology (GO), part of the larger Open Biomedical Ontologies (OBO) project, aims to develop and maintain a controlled vocabulary (including more than 40,000 terms) for describing genes and gene products in all species. It consists of three domains: cellular components (describes the parts of a cell, or its extracellular environment, where a gene product is active), molecular functions (describes the elementary activities of a gene product at the molecular level, such as ligand or catalysis), and biological processes (describes the biological molecular operations or events to which a gene or gene product contributes).

### [10] Visualization of automatically combined disease maps and pathway diagrams for rare diseases
- Authors: Piotr Gawron, D. Hoksza, Janet Piñero, M. Peña-Chilet, Marina Esteban-Medina et al.
- Year: 2023
- Venue: Frontiers in Bioinformatics
- URL: https://www.semanticscholar.org/paper/e056afeedddf14232c07099779301bdb7244a93d
- DOI: 10.3389/fbinf.2023.1101505
- PMID: 37502697
- PMCID: 10369067
- Citations: 2
- Summary: This work allows for an ad-hoc construction of molecular diagrams combined from different sources, preserving their layout and graphical style, but integrating them into a single resource, to reduce time consuming tasks of prototyping of a molecular disease map.
- Evidence snippets:
  - Snippet 1 (score: 0.543)
    > Investigation of causal mechanisms behind complex diseases is challenging, and one of key components of such investigations is knowledge about implicated molecular mechanisms and pathways.
    > Pathway databases like Reactome or WikiPathways (Martens et al., 2021;Gillespie et al., 2022) offer diagrammatic representations of such mechanisms, also for more prevalent diseases. Moreover, the recent emergence of different disease maps (Singh et al., 2020;Mazein et al., 2021;Ostaszewski et al., 2021) demonstrates the need for disease-oriented repositories of graphical knowledge to support computational pipelines.
    > At the same time, building disease maps or pathway diagrams requires a substantial curation effort, challenging for small research groups. Especially affected is the area of research on rare diseases (RDs), as these disorders are not prevalent enough to be represented in major bioinformatics resources or pathway databases. However, existing disease-focused resources may offer insights into specific RDs, if searched systematically. Thanks to available tools for translation of standard diagram formats and programmatic interfaces for querying interaction databases it is possible to integrate pieces of multiple data sources into on-the-fly prototype diagrams. For such diagrams to be accurate, it is necessary to precisely formulate search queries, for instance by incorporating standardized phenotypic descriptions of a particular disease, by using genotyping information or relevant omics readouts.
    > In this article we present a data-driven workflow for on-the-fly building visual and computational repositories of molecular disease mechanisms, focusing in particular on RDs. To this end, we query and combine contents of existing open access repositories of disease-related mechanisms. To ensure precision of the queries we relied on standardized definitions and encoding of disease phenotypes using Orphanet (Orpha, 1997) and Human Phenotype Ontology (Köhler et al., 2021). Users can specify their disease or its phenotypic description based on these resources, which then is used to identify genes and variants relevant for the disease mechanisms. Using these relevant genes, the workflow identifies enriched, publicly available pathway databases and disease maps, together with text mining results, to combine them into a custom disease map, generated on-the-fly.

### [11] Human Disease Ontology 2018 update: classification, content and workflow expansion
- Authors: L. Schriml, Elvira Mitraka, James B. Munro, B. Tauber, Mike Schor et al.
- Year: 2018
- Venue: Nucleic Acids Research
- URL: https://www.semanticscholar.org/paper/6b9b8616cdb4b56acf410e73be54164f59897df6
- DOI: 10.1093/nar/gky1032
- PMID: 30407550
- PMCID: 6323977
- Citations: 476
- Influential citations: 28
- Summary: The DO’s continual integration of human disease knowledge, evidenced by the more than 200 SVN/GitHub releases/revisions, includes the addition of 2650 new disease terms, a 30% increase of textual definitions, and an expanding suite of disease classification hierarchies constructed through defined logical axioms.
- Evidence snippets:
  - Snippet 1 (score: 0.542)
    > Defining diseases based on their anatomical location has long been the standard clinical method for classification utilized in medical textbooks (11). However, as knowledge of infectious agents, clinical genetics and cellular processes grew in the past 50 years, the need arose for the classification of disease to expand to include, where known, the etiological agents of disease. The heterogeneity of genetic diseases and the multi-organ, multi-cellular origin of cancers further challenges the ontological representation of complex clinical knowledge. Alternate, inferred disease classifications provide related, unique views of related diseases and provide a novel perspective to further our understandings of commonalities of diseases located in a common anatomical location, originating from a particular cell type or resulting from a common genetic mechanism. Cancers are traditionally classified based on pathologic criteria associated with the tumor's tissue of origin. However, the identification of pathological mutations through molecular-based methods has revealed the potential of novel molecular or immunotherapy strategies for cancer treatment (12)(13)(14)(15)(16)(17). Additionally, cell of origin is a promising novel mechanism for identifying molecularly related cancer types (18,19). Therefore, expanding how we define cancer molecular subtypes within a cancer molecular taxonomy is essential for advancing translational cancer research and for discerning the contribution of multiple factors towards disease initiation, progression and treatment efficacy (20)(21). Although the body of knowledge regarding the cellular, genetic and environmental basis of disease continues to grow, significant gaps remain in our understanding of mechanistic pathways linking cancer subtypes to environmental triggers and underlying genetic and cellular mechanisms. Consequently, advancements in cancer genomics research are impeded. Therefore, use of semantic standards (biomedical ontologies) will address this challenge and potentially reveal novel therapeutic strategies.

### [12] Progress in muscle research through the international congress of neuromuscular diseases (ICNMD): a narrative review
- Authors: C. Angelini
- Year: 2023
- Venue: European Journal of Translational Myology
- URL: https://www.semanticscholar.org/paper/ce3eb2b755d43f5526e89b51d9b2937bbea959e1
- DOI: 10.4081/ejtm.2023.11239
- PMID: 37144971
- PMCID: 10388601
- Citations: 3
- Summary: The future is evolving toward a major involvement of the pharmaceutical industry with new drugs and gene-delivered therapy, the use of biomarkers and robotics as well as of artificial intelligence, both for interpreting morphology, DNA, and imaging diagnostic, and such developments will be reflected in research presented in future Congresses.
- Evidence snippets:
  - Snippet 1 (score: 0.540)
    > We considered the papers on the following neuromuscular disorders: dystrophinopathies, dystroglycanopathies, myotonic dystrophies, facioscapulohumeral dystrophy, limb-girdle muscular dystrophies, congenital myotonias, congenital myopathies, and related terms or abbreviations, identifying different forms of muscular dystrophy. This led to the classification of them in terms of molecular genetic features (genes and functions of the respective proteins affected) rather than clinical symptoms, i.e. clinical pattern of weakness, mode of inheritance, and age of onset. 1 Genetic investigations have expanded our knowledge in muscular dystrophies and now more than 50 forms of neuromuscular disorders have been identified on molecular bases, each one with different clinical features such as. muscle pattern of involvement, variable course different genotype-phenotype correlation. Furthermore, next-generation sequencing (NGS) technology has led to the discovery of novel causative genes and differentiation of novel myopathies.

### [13] The Xenopus phenotype ontology: bridging model organism phenotype data to human health and development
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
  - Snippet 1 (score: 0.539)
    > Laboratory organisms, such as frogs, mice, fish, fruit flies and worms are essential to investigate conserved gene function and model human development, homeostasis and disease. In order for the experimental results in hundreds of thousands of published animal model papers to be computer readable, amenable to computational analysis and interrelated across species, the data must be curated using ontologies of controlled vocabulary describing genes, gene products, molecular and biological processes, anatomy, and phenotypes. Ontologies codify semantic relationships between biological concepts and are essential because natural language descriptions in publications are too variable, organism specific and cumbersome to be machine processed efficiently [1].
    > When biomedical ontologies initially began to proliferate the Open Biomedical Ontologies (OBO) consortium established a set of principles for ontology development to improve accessibility, specificity, and interoperability [2]. Curating with ontologies allows data from two papers using different phrases or synonyms to describe the same structure or phenotype (e.g. enlarged heart versus cardiac hypertrophy) to be annotated using the same ontology term and ID number. For a computer, the two experiments both use the same ID number and therefore contain data on the same anatomical structure. Ontologies also define the relationships between terms -for example the 'heart' is a part of the 'cardiovascular system' which also has its own unique ID number, thus papers on different parts of the cardiovascular system can be mapped to each other by a computer using this 'part_of' relationship ID. Ontologies can store many such relationships along with synonyms and cross-reference IDs to other ontologies, such as cellular components in an anatomy ontology being cross referenced to the equivalent Cell Component term in the Gene Ontology (GO) (RRID:SCR_002811) [3]. By curating data from thousands of publications with interconnected ontologies it is possible to build a web of knowledge that can be subjected to statistical and computational analyses. In the context of disease modeling, ontologies make it possible, in principle, to connect genotype and phenotype data from experiments in animal models with an understanding of pathological mechanisms associated with an orthologous human condition.

### [14] Ontology Based Information Extraction for Disease Intelligence
- Authors: P. C. Abeysiriwardana, S. Kodituwakku
- Year: 2012
- Venue: ArXiv
- URL: https://www.semanticscholar.org/paper/c690ecbf37878a217cefe895bf00c81044576aa8
- DOI: 10.7815/ijorcs.26.2012.051
- Citations: 14
- Summary: This research presents an Ontology based theoretical framework in the context of medical intelligence and country/region that allows the drug effects to be evaluated on disease symptoms and exposes genetic involvements in the human diseases.
- Evidence snippets:
  - Snippet 1 (score: 0.538)
    > The disease intelligence covers this part as well and the disease ontology will be instrumental in achieving better treatments than expected from HCLS knowledge base.
    > One of the researches carried out and presented in the 2008 International Conference on Bio informatics & Computational Biology (BIOCOMP'08) [15] is annotating the human genome with Disease Ontology. In this research it says that the human genome has been extensively annotated with Gene Ontology for biological functions, but minimally computationally annotated for diseases. This research tries to evaluate the mapping of existing genome data with the existing disease ontologies. But such a mapping lacks the power of intelligence which may only be formed by considering genetics relevant to humans specially extracted through diseased humans through clinical records of diseased etc. The subtle differences recorded within patients' records may give vital clues regarding remedial or preventive measures for those diseases. The above annotations will only pave way to identify defected human genes or responsible genes associated with the diseases. But it does not discover the genes which may show resistant to some diseases as there is no mechanism to compare sufficient clinical records of patients in such a mapping. Also it is not going to consider and compare genetics associated with diseased and genetics associated with infectious agents. This cited research basically considers genetically based diseases (genetic disorders) but not the diseases caused by infectious agents. So it considers only a specific domain of disease ontology and human genome. The disease ontology discussed in this research covers more general and widely covered disease ontology which would be the minimum need for disease intelligence.
    > Another interesting ontology-based system is MeSH (Medical Subject Headings) [16] which has been listed as one of the prominent project under U.S. National Library of Medicine -National Institutes of Health and shows some relevance in regard to disease intelligence. It is a vocabulary thesaurus consists of sets of terms and naming descriptors in a hierarchical structure. This hierarchical structure permits searching of these terms at various levels of specificity. MeSH descriptors are arranged in both an alphabetic and a hierarchical structure. It has concepts called 'Headings'. At the most general levels of this hierarchical structure there are broad headings such as 'Anatomy' and 'Mental Disorders'. At the deep of the hierarchy more specific headings can be found.

### [15] Developing a Knowledge Graph for Pharmacokinetic Natural Product-Drug Interactions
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
  - Snippet 1 (score: 0.535)
    > Entities from the OBO Foundry ontologies (diseases from Mondo Disease Ontology [25]; phenotypes from Human Phenotype Ontology [26]; anatomical entities from Uber Anatomy Ontology [27]; biological processes, cellular components, and molecular functions from Gene Ontology [28]; proteins from Human Protein Ontology [29]; pathways from Pathway Ontology [30]; chemicals from ChEBI ontology [22]; genes and variants from Sequence Ontology [31]; and cells from Cell Ontology [32] and Cell Line Ontology [33]) and linked data sources were integrated in the KG with the PheKnowLator workflow.
    > In addition to the ontologies and data sources originally included in the PheKnowLator workflow [34], we extended the workflow to include the Ontology of Adverse Events [35] and data from the following drug data sources in the ontology-grounded KG:
    > • Drug Interaction Knowledge Base (DIKB) (v2017) [36,37]: evidence of enzyme substrates and inhibition, including in vitro information, drug label statements, and results from randomized clinical trials. To simplify the knowledge representation, only the positive evidence present in DIKB was included in the KG.
    > • Drug Central database (v2017) [38]: in vitro evidence of enzyme inhibition, drug-transporter interactions, drug-bacteria interactions, and enzyme and transporter substrates.
    > • FDA Drug Interaction database (v2017) [39]: in vitro and clinical evidence of enzyme and transporter substrates and inhibitors. We included all data where the reported fold change in area under the receiver operating characteristic curve of the drug substrate for an enzyme or transporter is at least 2-fold in the presence of a purported inhibitor drug. This cut-off was chosen because it represents strong positive evidence of a clinically measurable pharmacokinetic mechanism (i.e., the primary drug clearance pathway involves a specific enzyme or transporter that can be inhibited by a drug to a clinically measurable extent).
    > The 2017 versions of the above databases were included to enable time-slicing in the KG. The timeslicing approach for KG evaluation splits the graph to predict chronologically later links.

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
  - Snippet 1 (score: 0.534)
    > As mentioned already, the aim of these new ontologies is to support kidney disease research. As illustrated by the examples below, ontologies have the potential to enhance our understanding of kidney disease by enabling deep phenotyping of kidney disease tissue, allowing us to identify new classifications and subclassifications of common kidney diseases and previously unrecognized relationships between clinical, anatomical, pathological and molecular phenotypes.
    > For instance, the current clinical approach to diagnose kidney disease is based on patient demographics, medical history of past and present illnesses, physical examination and laboratory tests. One of the first goals of clinical evaluation is to establish a cause of kidney disease. While nephrologists often use their clinical judgement to infer the cause of kidney disease from the patient's medical history, laboratory values and other clinical features, a kidney biopsy sample is sometimes necessary to establish the underlying cause of kidney disease. Biopsy samples are routinely evaluated with standard histopathological approaches, including light microscopy with specialized staining, immunofluorescence microscopy and electron microscopy. The incorporation of molecular features captured by high-throughput evaluation of kidney biopsy samples is not currently the standard of care. Combining these molecular features with the standard clinical, laboratory and pathology data through the use of ontologies may reveal previously unrecognized subtypes of kidney diseases. Transcriptomic, proteomic and metabolomic data can also be integrated to redefine the classification or categorization of kidney disease and identify driver cell types and potential therapeutic targets 50 .
    > Cell type-specific gene, protein and metabolite expression profiles translate into cell type-specific functions that regulate the functions of tissues, organs and, finally, whole organisms. Although cell ontologies allow the characterization of pathways that underlie cellular physiology from molecular profiles, the integration of cell physiology with kidney physiology and pathophysiology, as well as whole body function, requires an integrated ontology that spans multiple levels. For example, the COL4A3 gene has an integral role in the organization of the glomerular basement membrane, which is critical for the proper filtration barrier function of the kidney.

### [17] The Bone Dysplasia Ontology: integrating genotype and phenotype information in the skeletal dysplasia domain
- Authors: T. Groza, J. Hunter, A. Zankl
- Year: 2012
- Venue: BMC Bioinformatics
- URL: https://www.semanticscholar.org/paper/cf3410328dbb7e198b6ed2233cd7298e646a15df
- DOI: 10.1186/1471-2105-13-50
- PMID: 22449239
- PMCID: 3338382
- Citations: 30
- Influential citations: 1
- Summary: The Bone Dysplasia Ontology represents the most comprehensive structured knowledge source for the skeletal dysplasias domain and provides the means for integrating and annotating clinical and research data, not only at the generic domain knowledge level, but also at the level of individual patient case studies.
- Evidence snippets:
  - Snippet 1 (score: 0.533)
    > The Open Biomedical Ontologies Foundry http://www.obofoundry.org/ [11] represents the most prominent collaborative collection of biomedical ontologies, while the NCBO BioPortal http://bioportal.bioontology.org/ [12] is currently the most comprehensive ontology repository in this domain. Ontologies hosted in or linked from these two access points vary widely in size (ranging from several hundreds to hundreds of thousands of concepts) and domain (from imaging methods to cell behaviour or clinical terminology). While an extensive number of biomedical topics have been covered, there remain topics where more comprehensive documentation is required. One such topic is the skeletal dysplasia domain.
    > The Bone Dysplasia Ontology aims to complement the spectrum of existing ontologies and address the specific knowledge representation shortcomings of the ISDS Nosology. Its main role is to provide the scaffolding required for a comprehensive, accurate and formal representation of the genotypes and phenotypes involved in skeletal dysplasias, together with their specific and disease-oriented constraints. As opposed to the current ISDS Nosology, the ontology enables a shared conceptual model, formalised in a machine-understandable description, in addition to a continuous evolution and a foundational building block for facilitating knowledge extraction and reasoning. The symbiosis between the ontology and the community-driven knowledge curation platform built to support its evolution enables collaborative and incremental acquisition and encoding of advances by the experts in the field. Ultimately, it underpins mechanisms for sharing and re-use of data and information and advanced reasoning techniques for semi-automated diagnosis or disease features extraction.

### [18] The Notch signaling pathway in skeletal muscle health and disease
- Authors: D. Vargas-Franco, R. Kalra, Isabelle Draper, Christina A. Pacak, A. Asakura et al.
- Year: 2022
- Venue: Muscle & Nerve
- URL: https://www.semanticscholar.org/paper/2bc32ef6a1acc95f1c31b7e3ef5a268aadda4024
- DOI: 10.1002/mus.27684
- PMID: 35968817
- PMCID: 9804383
- Citations: 43
- Summary: The clinical syndromes associated with pathogenic variants in each of these genes, known molecular and cellular functions of their protein products with a particular focus on the Notch signaling pathway, and potential novel therapeutic targets that may emerge from further investigations of these diseases are reviewed.
- Evidence snippets:
  - Snippet 1 (score: 0.533)
    > Since the landmark discovery in 1986 of DMD (dystrophin), 1 the causative gene for Duchenne muscular dystrophy (DMD) and Becker muscular dystrophy (BMD), dozens of additional genes have been associated with various phenotypic subtypes of muscular dystrophy.
    > Common disease mechanisms across multiple subtypes have, however, been more difficult to identify, with only a few major clusters such as the dystroglycanopathies identified to date. Given the common phenotypic features within muscular dystrophy categories, such as limb-girdle muscular dystrophy (LGMD), there is a high likelihood that convergent disease mechanisms exist across more muscular dystrophy subtypes than is currently recognized.
    > There are therapeutic implications of identifying deeper biological ties between muscular dystrophy subtypes. In recent years, the US Food and Drug Administration (FDA) has approved several molecular and genetic therapies for neuromuscular disorders that target specific genes and even specific mutation types within those genes. These approaches are being applied to ever rarer forms of muscular dystrophies. However, proceeding through the preclinical and clinical research studies needed to attain FDA approval for a new therapy is lengthy and costly, and on the current trajectory it will be decades before molecular and genetic therapies are available for all known subtypes of muscular dystrophy.
    > The identification and characterization of disease mechanisms that are shared by multiple muscular dystrophy subtypes could pave the way for new pathway-based treatments that have therapeutic effects for multiple disease subtypes. 2 This has the potential to accelerate the timeline for broader therapeutic coverage of patients with muscular dystrophy, with a greater impact on the entire muscular dystrophy population.
    > One disease mechanism that bears further analysis is the Notch signaling pathway, which is known to maintain muscle stem cell (MuSC, also known as satellite cell) quiescence. Recently, three different muscle disease genes that are known to interact with the Notch signaling pathway have been identified: MEGF10, POGLUT1, and most recently JAG2.

### [19] Ontological phenotype standards for neurogenetics
- Authors: S. Köhler, S. Doelken, A. Rath, S. Aymé, P. Robinson
- Year: 2012
- Venue: Human Mutation
- URL: https://www.semanticscholar.org/paper/4d7fef432bd0e72c6d3e12dd9f3f5996c8a6a33f
- DOI: 10.1002/humu.22112
- PMID: 22573485
- Citations: 39
- Influential citations: 2
- Summary: It is demonstrated how the Human Phenotype Ontology (HPO) can be incorporated into efforts to unravel the molecular basis of neurogenetic diseases and to correlate pathogenetic mechanisms with clinical signs and symptoms by providing a systematic semantic representation of phenotypic abnormalities encountered in human genetic diseases.
- Evidence snippets:
  - Snippet 1 (score: 0.533)
    > and long lists of differential diagnoses; the challenge is often to identify rare neurological diseases, especially those that require an individualized approach to clinical management [Chinnery, 2010]. Many rare neurological diseases are genetic in origin, and are associated with one or more functional and structural abnormalities of the nervous system. They originate from a wide spectrum of molecular and cellular defects and include skeletal muscle channelopathies, neuropathies, epilepsies, neurovascular disorders, neurocutaneous syndromes, mitochondrial diseases, nondegenerative movement disorders, inherited ataxias, neurodegenerative disorders, dementias, myopathies, and muscular atrophies. Currently, the classification of rare neurological diseases in the Orphanet database lists more than 2,400 different diseases. The differential diagnosis can be a daunting challenge for physicians, and affected patients may wait years before receiving a correct and precise diagnosis. For many patients, the underlying cause of the clinical manifestations may remain unknown.
    > Several major international initiatives in neuroscience have emerged with the goal of developing computational models of the brain including the Neuroscience Information Framework and the Human Brain Project [Gardner et al., 2008]. Ontologies are playing a major role in these efforts to ensure interoperability across neuroscience databases, to integrate neuroscience information from disparate sources to improve our understanding of the brain, and to enable computer reasoning. In computer science, the word "ontology" is used to describe a structured, automated representation of the knowledge within a certain domain in fields such as science, government, industry, and healthcare. Ontology provides a classification of the entities within a domain, whereby each entity is said to make up a term of the ontology. Furthermore, ontology must specify the semantic relationships between the entities, whereby any term may have multiple parents reflecting multiple semantic relationships. Thus, ontology can be used to define a standard, controlled vocabulary for a scientific field [Robinson and Bauer, 2011].
    > A number of different ontologies are relevant for the neurosciences and clinical neurology. The Foundational Model of Anatomy (FMA) [Rosse and Mejino, 2003] provides a unifying framework for human anatomy that describes the various entities that make up the body together with the relations between them.

### [20] Gene Selection for Multiclass Prediction by Weighted Fisher Criterion
- Authors: J. Xuan, Y. Wang, Yi-Bin Dong, Yuanjian Feng, Bin Wang et al.
- Year: 2007
- Venue: EURASIP Journal on Bioinformatics and Systems Biology
- URL: https://www.semanticscholar.org/paper/b2d60f14adcbd67a857cd24ca5345685eff7fd75
- DOI: 10.1155/2007/64628
- PMID: 17713593
- PMCID: 3171347
- Citations: 24
- Summary: Experimental results demonstrated that the two-step gene selection method is able to identify a subset of highly discriminative genes for improved multiclass prediction.
- Evidence snippets:
  - Snippet 1 (score: 0.532)
    > The differential diagnosis of these four disorders is typically not difficult. FSHD is an adult disorder showing dominant inheritance of a subtelomeric deletion of chromosome 4q sequence that is detected using DNA tests [32]. This is a repetitive sequence, and it is not clear what the biochemical consequences of this deletion are. Duchenne muscular dystrophy is a childhood disease showing "frame-shift" mutations of the dystrophin gene, and loss of function of the protein [35,36]. Becker muscular dystrophy is typically an adult disease, with "in-frame" deletions of the dystrophin gene leading to production of abnormal, yet semifunctional dystrophin protein.
    > Dystrophin is a component of the plasma membrane cytoskeleton in muscle cells (myofibers), where it stabilizes the membrane. The fourth studied group, dysferlin deficiency, is also called Limb-girdle muscular dystrophy 2B (LGMD 2B). This is a recessively inherited adult disease that shows clinical symptoms very similar to Becker muscular dystrophy, but is due to loss of a trans membrane protein, dysferlin, that seems involved in vesicle traffic. Patients with complete dysferlindeficiency by immunoblot typically have mutations of the corresponding gene.
    > While it is promising to diagnose these four disorders using molecular signatures, the molecular pathophysiology downstream of the primary defect is very poorly understood. Each of these disorders shows some enigmatic clinical and histological features, yet these have been difficult to tie to the primary gene and protein problem. Thus, this data set and the analysis of this using the two-step IDG/JDG selection methods described here provide potential new insights into the molecular pathophysiology of the muscular dystrophies. In considering the 11 diagnostic genes, we looked at what was known about the function of each of these genes, and then began to build a model for molecular pathophysiology based upon the IDG/JDG analyses.

## Notes

- This provider combines `search_papers_by_relevance` with `snippet_search`.
- No synthesis or second-stage model call is performed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 11 |
| Unverifiable | 0 |
| References weighed for topical relevance | 26 |
| On topic | 10 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:36933632` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1186/s12859-019-3157-y` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1098/rsfs.2012.0055` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1093/bioadv/vbad033` (1 mention) - Identifier did not resolve to a record
- `DOI:10.4018/ijswis.297141` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1186/s12859-022-04636-8` (1 mention) - Identifier did not resolve to a record
- `DOI:10.7815/ijorcs.26.2012.051` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.jbi.2023.104341` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41581-020-00335-w` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/mus.27684` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1155/2007/64628` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 3 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.