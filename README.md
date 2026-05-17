Heterogenous standards and formats complicate the integration of datasets in modern clinical research.

The goal of this project is to demonstrate the transformation of inconsistent and fragmented clinical data into a standardized dataset suitable for downstream machine learning and research applications. A pipeline has been built to harmonize clinical datasets from multiple sources into a unified, analysis-ready format.

This project combines the following datasets:

    1. PhysioNet's MIMIC-IV Clinical Database (Demo Version)

        The demo version of this database is a publicly available relational database consisting of tables grouped into two modules: hosp and icu. The aim of these modules is to highlight their intended use and provenance. Although the demo is public, patient data (demographics and vitals) has been de-identified for privacy. Data files are distributed in comma separated value (CSV) format following the RFC 4180 standard. This project focuses on the patients.csv and the admissions.csv files from the hosp module. An additional file is included: demo_subject_id.csv. This is a list of the subject_id used to filter the parent MIMIC-IV database to the demo subset. The demo shares an identical schema and structure to the equivalent version of the parent MIMIC-IV. For the most recent and detailed description of the database structure, see the MIMIC-IV Clinical Database page, the MIMIC-IV website, and the MIMIC-IV online documentation. 
        
        Dataset Citation: Johnson, A., Bulgarelli, L., Pollard, T., Horng, S., Celi, L. A., & Mark, R. (2023). MIMIC-IV Clinical Database Demo (version 2.2). PhysioNet. RRID. https://doi.org/10.13026/dp1f-ex47

        Introductory Paper Citation: Goldberger, A., Amaral, L., Glass, L., Hausdorff, J., Ivanov, P. C., Mark, R., ... & Stanley, H. E. (2000). PhysioBank, PhysioToolkit, and PhysioNet: Components of a new research resource for complex physiologic signals. Circulation [Online]. 101(23), pp. e215–e220. RRID.
    
    2. Kaggle Heart Disease Dataset
    
        This dataset includes cardiovascular risk factors (e.g. age, sex, blood pressure, and cholesterol levels) and the "target" field (which represents presence of heart disease in the patient, valued 0 = no disease and 1 = disease). The parent dataset was donated to UC Irvine's Machine Learning Repository on June 30th, 1988. It was produced by four databases from Cleveland, Hungary, Switzerland, and VA Long Beach (the names and social security numbers of the patients were recently removed from the databases and replaced with dummy values).

        Attribute Information:

        1.  age (in years)
        2.  sex (2 values)
        3.  chest pain type (4 values)
        4.  resting blood pressure (in mm Hg on admission to the hospital)
        5.  serum cholestoral in mg/dl
        6.  fasting blood sugar > 120 mg/dl
        7.  resting electrocardiographic results (values 0,1,2)
        8.  maximum heart rate achieved
        9.  exercise induced angina (2 values)
        10. oldpeak = ST depression induced by exercise relative to rest
        11. the slope of the peak exercise ST segment
        12. number of major vessels colored by flourosopy (3 values)
        13. thal (0 = normal; 1 = fixed defect; 2 = reversable defect)
        14. target (2 values)

        URL to Dataset: https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset

        Parent Dataset Citation: Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). Heart Disease [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C52P4X.

        Introductory Paper Citation: Detrano, R.C., Jánosi, A., Steinbrunn, W., Pfisterer, M.E., Schmid, J., Sandhu, S., Guppy, K.H., Lee, S., & Froelicher, V. (1989). International application of a new probability algorithm for the diagnosis of coronary artery disease. The American journal of cardiology, 64 5, 304-10.
        
    3. Kaggle Medical Cost Personal Dataset

        This dataset contains 7 demographic and health-related variables (e.g., age, BMI, smoking status) along with healthcare cost information.

        Attribute Information:

        1. age (of primary beneficiary in years)
        2. sex (of insurance contractor -- male/female)
        3. bmi (Body mass index, a ratio between body weight and height (kg / m ^ 2), ideally between 18.5 and 24.9)
        4. children (Number of children covered by health insurance / Number of dependents)
        5. smoker (2 values)
        6. region (beneficiary's residential area in the US -- northeast/southeast/southwest/northwest)
        7. charges (individual medical costs billed by health insurance)

        URL to Dataset: https://www.kaggle.com/datasets/mirichoi0218/insurance?select=insurance.csv

        Parent Dataset Citation: Lantz, B. (2013). Machine learning with R: Learn how to use R to apply powerful machine learning methods and gain an insight into real-world applications. Birmingham, UK: Packt Publishing.

    4. Kaggle Diabetes Dataset

        Several constraints were placed on the selection of the instances in this database from the parent database. In particular, all patients here are females at least 21 years old of the Pima Indian heritage in Phoenix, AZ. The parent dataset is originally from the National Institute of Diabetes and Digestive and Kidney Diseases, created to help experts predict whether a patient has diabetes based on diagnostic measurements.

        Attribute Information:
        
        1. pregnancies (number of times pregnant)
        2. glucose (plasma glucose concentration a 2 hours in an oral glucose tolerance test)
        3. blood pressure (diastolic blood pressure in mm Hg)
        4. skin thickness (triceps skin fold thickness in mm)
        5. insulin (2-Hour serum insulin in mu U/ml)
        6. bmi (weight in kg/(height in m)^2)
        7. diabetes pedigree function
        8. age (in years)
        9. outcome (2 values)

        URL to Dataset: https://www.kaggle.com/datasets/mathchi/diabetes-data-set

        Parent Dataset Citation: 
            (a) Original owners: National Institute of Diabetes and Digestive and Kidney Diseases
            (b) Donor of database: Vincent Sigillito (vgs@aplcen.apl.jhu.edu)
                Research Center, RMI Group Leader
                Applied Physics Laboratory
                The Johns Hopkins University
                Johns Hopkins Road
                Laurel, MD 20707
                (301) 953-6231
            (c) Date received: 9 May 1990

        Introductory Paper Citation: Smith,~J.~W., Everhart,~J.~E., Dickson,~W.~C., Knowler,~W.~C., \& Johannes,~R.~S. (1988). Using the ADAP learning algorithm to forecast the onset of diabetes mellitus.  In {\it Proceedings of the Symposium on Computer Applications and Medical Care} (pp. 261--265).  IEEE Computer Society Press.


    5. Simulated Clinical Trial Dataset
    
        A synthetically generated dataset designed to demonstrate integration between observational data and experimental clinical trial data in the absence of publicly linkable identifiers, including treatment groups, imputed outcomes, and longitudinal measurements.