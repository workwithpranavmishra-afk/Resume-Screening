# skills_db.py
# A hand-made list of skills the system knows about.
# Key   -> the skill name we show in results
# Value -> the different ways people write the same skill in a resume

SKILLS = {
    # Programming languages
    "Python": ["python", "python3"],
    "Java": ["java", "core java"],
    "C++": ["c++", "cpp"],
    "C": ["c programming", "c language"],
    "JavaScript": ["javascript", "js", "es6"],
    "TypeScript": ["typescript"],
    "SQL": ["sql", "mysql", "postgresql", "postgres", "sqlite", "pl/sql"],
    "R": ["r programming", "r language"],
    "Go": ["golang"],
    "Kotlin": ["kotlin"],

    # AI / ML / Data
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "dl", "neural networks", "neural network"],
    "Natural Language Processing": ["natural language processing", "nlp", "text mining"],
    "Computer Vision": ["computer vision", "image processing", "opencv"],
    "Scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "TensorFlow": ["tensorflow", "tf.keras"],
    "Keras": ["keras"],
    "PyTorch": ["pytorch", "torch"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Matplotlib": ["matplotlib", "seaborn"],
    "Data Analysis": ["data analysis", "data analytics", "exploratory data analysis", "eda"],
    "Data Visualization": ["data visualization", "data visualisation", "power bi", "tableau"],
    "Statistics": ["statistics", "statistical analysis", "probability"],
    "Large Language Models": ["llm", "llms", "large language models", "gpt", "langchain", "rag"],
    "Hugging Face": ["hugging face", "huggingface", "transformers"],
    "spaCy": ["spacy"],
    "NLTK": ["nltk"],

    # Web / backend
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3", "tailwind", "bootstrap"],
    "React": ["react", "react.js", "reactjs"],
    "Node.js": ["node.js", "nodejs", "node js", "express.js"],
    "Django": ["django"],
    "Flask": ["flask"],
    "FastAPI": ["fastapi"],
    "REST API": ["rest api", "rest apis", "restful", "api development"],
    "Streamlit": ["streamlit"],

    # Tools / cloud / devops
    "Git": ["git", "github", "gitlab", "version control"],
    "Docker": ["docker", "containerization"],
    "Kubernetes": ["kubernetes", "k8s"],
    "AWS": ["aws", "amazon web services", "ec2", "s3", "lambda"],
    "Azure": ["azure", "microsoft azure"],
    "Google Cloud": ["gcp", "google cloud"],
    "Linux": ["linux", "ubuntu", "shell scripting", "bash"],
    "MongoDB": ["mongodb", "mongo"],
    "Excel": ["excel", "ms excel", "advanced excel"],
    "Jupyter": ["jupyter", "jupyter notebook", "google colab"],

    # CS fundamentals
    "Data Structures": ["data structures", "dsa", "algorithms"],
    "OOP": ["oop", "object oriented programming", "object-oriented"],
    "DBMS": ["dbms", "database management"],
    "Operating Systems": ["operating systems"],
    "Computer Networks": ["computer networks", "networking"],

    # Soft skills
    "Communication": ["communication", "presentation skills"],
    "Teamwork": ["teamwork", "team player", "collaboration"],
    "Problem Solving": ["problem solving", "problem-solving", "analytical thinking"],
    "Leadership": ["leadership", "team lead", "led a team"],
}

# Degrees we look for while reading the education section
DEGREES = {
    "B.Tech": ["b.tech", "btech", "b. tech", "bachelor of technology"],
    "B.E.": ["b.e.", "bachelor of engineering"],
    "BCA": ["bca", "bachelor of computer applications"],
    "B.Sc": ["b.sc", "bsc", "bachelor of science"],
    "M.Tech": ["m.tech", "mtech", "master of technology"],
    "MCA": ["mca", "master of computer applications"],
    "M.Sc": ["m.sc", "msc", "master of science"],
    "MBA": ["mba"],
    "Ph.D": ["ph.d", "phd", "doctorate"],
}
