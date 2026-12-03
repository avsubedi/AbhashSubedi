import streamlit as st

st.set_page_config(
    page_title='Abhash Subedi | Resume',
    page_icon='📄',
    layout='wide',
)

st.markdown('[Github] (https://github.com/avsubedi) | [LinkedIn] (www.linkedin.com/in/abhash-subedi-20325b208)')

RESUME = {
    'name': 'ABHASH SUBEDI',
    'location': 'Vancouver, BC, Canada',
    'email': 'stkavash1@gmail.com',
    'status': 'Canadian/Nepali Citizen | Open to Relocation',
    
    'summary': (
        'Entry-level machine learning engineer with hands-on experience in Python and PyTorch, '
        'transformer models, computer vision and model evaluation. Builds the full workflow: '
        'cleaning and preparing datasets with Pandas and SQL, training and comparing models, '
        'measuring quality with accuracy, precision, recall, F1 and RAGAS, and shipping working '
        'applications. Has built a transformer translation app, RAG pipelines, tool-calling LLM '
        'agents and a computer vision tracker. AWS Certified Generative AI Developer - '
        'Professional (Early Adopter) with a cybersecurity background (RITX MicroMasters); '
        'completing an MSc in Information Technology (AI Specialization), expected early 2027.'
    ),
    'certifications': [
        'AWS Certified Generative AI Developer - Professional (Early Adopter) | AWS | Mar 2026',
        'CompTIA Pentest+ (Expired) | CompTIA',
    ],
    'technical_skills': {
        'ML & Deep Learning': (
            'Python, PyTorch, Scikit-learn, Hugging Face Transformers, neural networks, '
            'CNNs (computer vision), supervised classification, feature engineering, '
            'model selection and comparison'
        ),
        'Evaluation & Data': (
            'accuracy, precision, recall, F1, RAGAS for LLM/RAG evaluation; dataset cleaning, '
            'transformation and preprocessing with Pandas and SQL; Jupyter and Google Colab notebooks'
        ),
        'Generative AI & NLP': (
            'transformer models, LLM APIs (Gemini, Amazon Bedrock), prompt engineering, RAG, '
            'chunking strategies, vector embeddings and stores (Chroma), LangChain and LangGraph '
            'agents, tool calling, agent memory, responsible AI guardrails'
        ),
        'Deployment & Tools': (
            'Git, Linux, REST APIs, CI/CD concepts, Streamlit, AWS '
            '(Bedrock, SageMaker, Lambda, S3, IAM)'
        ),
        'Security': (
            'ML for network threat detection; ethical hacking labs with Kali Linux, '
            'Burp Suite and Metasploit'
        ),
        'Languages': 'Python, C#, SQL, C/C++, Java',
    },
    'projects': [
        {
            'title': 'Translation AI App | Python, Hugging Face Transformers, Streamlit',
            'details': [
                'Built an end-to-end translation application on pre-trained transformer models, '
                'with custom post-processing of model output and a Streamlit interface.'
            ],
        },
        {
            'title': 'PDF Question-Answering RAG System | Python, LangChain, Chroma, Gemini',
            'details': [
                'Building a retrieval-augmented generation system over a folder of many PDFs, '
                'using vector embeddings, a Chroma store for retrieval and Gemini to generate '
                'answers grounded in the documents.',
                'Diagnosed embedding API rate-limit (429) failures and fixed them by moving '
                'embedding generation to a local model, keeping ingestion reliable.',
            ],
        },
        {
            'title': 'LangChain Tool-Calling Agent | Python, LangChain, LangGraph, Gemini 2.5 Flash',
            'details': [
                'Built an agent that decides when to call external tools (a weather API and a '
                'power-calculation tool), with typed inputs, in-memory multi-turn conversation '
                'memory and multi-step requests handled in a single run.'
            ],
        },
        {
            'title': 'Currency Exchange Agent | Python, LangChain, Gemini, REST APIs',
            'details': [
                'Built an agent that pulls live exchange rates from the Frankfurter API with '
                'configurable settings (no hard-coded values); extending it to flag favourable '
                'rates or currency news automatically.'
            ],
        },
        {
            'title': 'NBA Game Winner Predictor | Python, nba_api',
            'details': [
                'Built a model that predicts NBA game winners using historical game data pulled '
                'from the nba_api library.'
            ],
        },
        {
            'title': 'Pandas & SQL Data Repositories | Python, Pandas, SQL, GitHub',
            'details': [
                'Published open-source examples of dataset cleaning, transformation and database '
                'queries, the data-preparation steps that come before model training.'
            ],
        },
        {
            'title': 'Android Games: RunFR & Kracked | C#, Git, Google Play',
            'details': [
                'Designed, built and published two games to the Google Play Store, taking each '
                'from concept to release.'
            ],
        },
    ],
    'training_and_lab_work': [
        'LLM and RAG evaluation (AWS Bedrock): built pipelines for document ingestion, '
        'embedding generation, retrieval and response orchestration; used chunking strategies '
        'and RAGAS metrics to improve relevance and reduce hallucinations.',
        'Supervised classification: engineered features, selected models and evaluated '
        'classifiers on network traffic data using accuracy, precision, recall and F1.',
        'Data-to-model workflow: clean and prepare datasets with Pandas, then train and '
        'evaluate models in PyTorch.',
    ],
    'academic_research': [
        {
            'title': (
                'Explainability, Robustness, and Security in Autonomous Vehicle AI Systems: '
                'A Review and Research Framework'
            ),
            'details': [
                'Wrote a structured review of AI in autonomous vehicles covering sensor fusion, '
                'explainable AI (XAI), deep reinforcement learning, edge-case perception and '
                'V2X communication security, with IEEE-style citations.'
            ],
        },
        {
            'title': (
                'Quantum Threat: How Quantum Computers Will Break Encryption | '
                'MSc coursework, Cyber Security Management'
            ),
            'details': [
                "Analysed Shor's and Grover's algorithms, RSA and ECC vulnerability, "
                '"harvest now, decrypt later" attacks and post-quantum cryptography '
                '(NIST standards, lattice-based schemes).'
            ],
        },
    ],
    'experience': [
        {
            'role': 'AI Intern | Renegade Nepal, Kathmandu, Nepal | 1 Jul 2026 - 15 Aug 2026',
            'details': [
                'Processed and analyzed operational data with Python (Pandas) and SQL, writing '
                'queries and scripts to prepare datasets for downstream tasks.',
                'Joined daily Scrum meetings and sprint reviews, gaining hands-on experience in '
                'professional software delivery using agile methods.',
            ],
        },
        {
            'role': (
                'Computer Science Instructor (Primary Level) | Deerwalk School, Kathmandu, Nepal | '
                '9 Nov 2025 - 11 Feb 2026'
            ),
            'details': [
                'Taught computational thinking, algorithmic logic and introductory programming, '
                'explaining technical ideas clearly to beginners.'
            ],
        },
        {
            'role': 'Mathematics & Science Tutor | Tutor Doctor, BC, Canada | 3 Sep 2021 - 23 Jan 2022',
            'details': [
                'Delivered personalised 1-on-1 tutorials, building communication and mentoring skills.'
            ],
        },
    ],
    'education': [
        {
            'program': (
                'MSc in Information Technology (AI Specialization), Expected early 2027 | '
                'London Met University at Islington College, Kathmandu'
            ),
            'details': [
                'Focus: distributed intelligent agents, cloud-based AI deployment, '
                'AI ethics and architecture.'
            ],
        },
        {
            'program': (
                'BSc in Biological Science | Simon Fraser University, Burnaby, BC, Canada | Apr 2025'
            ),
            'details': ['Applied Python and R to statistical data analysis and scientific modelling.'],
        },
        {
            'program': 'MicroMasters in Cybersecurity (Graduate Level) | RITx, edX | Sep 2024',
            'details': [],
        },
    ],
}

ALL_SECTIONS = [
    'Summary',
    'Experience',
    'Projects',
    'Technical Skills',
    'Education',
    'Certifications',
    'Academic Research',
    'Training & Lab Work',
]

st.sidebar.title('Navigation')
selected_sections = st.sidebar.multiselect(
    'Sections to display',
    options=ALL_SECTIONS,
    default=ALL_SECTIONS,
)

st.title(RESUME['name'])
st.caption(f"{RESUME['location']} | {RESUME['email']} | {RESUME['status']}")

if 'Summary' in selected_sections:
    st.header('Professional Summary')
    st.write(RESUME['summary'])

if 'Experience' in selected_sections:
    st.header('Professional Experience')
    for exp in RESUME['experience']:
        st.subheader(exp['role'])
        for detail in exp['details']:
            st.markdown(f'- {detail}')

if 'Projects' in selected_sections:
    st.header('Projects')
    for proj in RESUME['projects']:
        st.subheader(proj['title'])
        for detail in proj['details']:
            st.markdown(f'- {detail}')

if 'Technical Skills' in selected_sections:
    st.header('Technical Skills')
    for category, skills in RESUME['technical_skills'].items():
        st.markdown(f'**{category}:** {skills}')

if 'Education' in selected_sections:
    st.header('Education')
    for edu in RESUME['education']:
        st.subheader(edu['program'])
        for detail in edu['details']:
            st.markdown(f'- {detail}')

if 'Certifications' in selected_sections:
    st.header('Certifications')
    for cert in RESUME['certifications']:
        st.markdown(f'- {cert}')

if 'Academic Research' in selected_sections:
    st.header('Academic Research')
    for paper in RESUME['academic_research']:
        st.subheader(paper['title'])
        for detail in paper['details']:
            st.markdown(f'- {detail}')

if 'Training & Lab Work' in selected_sections:
    st.header('Training & Lab Work')
    for item in RESUME['training_and_lab_work']:
        st.markdown(f'- {item}')

