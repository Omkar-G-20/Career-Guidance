"""
Career Guidance — Data Injection Module
Complete role database with skill mappings, company data, salary ranges, roadmaps, and courses.
"""

# ─────────────────────────────────────────────────────────────
# ROLES DATABASE
# Each role has: core_skills, extra_skills, package, domain,
# companies, roadmap, courses, description
# ─────────────────────────────────────────────────────────────

ROLES_DB = {
    # ── AI / ML Domain ──
    "ai_engineer": {
        "name": "AI Engineer",
        "domain": "AI / ML",
        "core_skills": ["Python", "TensorFlow", "PyTorch"],
        "extra_skills": ["Machine Learning", "SQL", "Deep Learning"],
        "package": "₹8–25 LPA",
        "description": "Builds, tests, and deploys scalable AI models and integration scripts, automating reasoning workflows for enterprise systems.",
        "companies": [
            {"name": "Google", "salary": "₹18–35 LPA", "details": "Developing next-gen AI systems for search and cloud products in Bengaluru."},
            {"name": "Microsoft", "salary": "₹15–25 LPA", "details": "Building AI copilot integrations and enterprise automation in Hyderabad."},
            {"name": "OpenAI", "salary": "₹40+ LPA", "details": "Frontier AI research and deployment of large-scale models."},
            {"name": "NVIDIA", "salary": "₹15–30 LPA", "details": "GPU-accelerated AI model optimization and CUDA kernel development in Bengaluru."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Establish proficiency in Python, core ML theory (supervision, regression), and SQL databases."},
            {"phase": "Phase 2", "description": "Learn neural networks paradigms, TensorFlow/PyTorch, and backpropagation optimization."},
            {"phase": "Phase 3", "description": "Practice deploying models as API endpoints using FastAPI and study basic cloud hosting."}
        ],
        "courses": [
            {"name": "AI Engineer Certification by Microsoft", "link": "https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-engineer/"},
            {"name": "Introduction to Artificial Intelligence (Elements of AI)", "link": "https://www.elementsofai.com/"}
        ]
    },
    "ml_engineer": {
        "name": "ML Engineer",
        "domain": "AI / ML",
        "core_skills": ["Python", "TensorFlow", "PyTorch"],
        "extra_skills": ["Scikit-learn", "Statistics", "NumPy", "Pandas"],
        "package": "₹8–22 LPA",
        "description": "Builds, deploys, and optimizes algorithms that enable machines to learn from data patterns. Bridges data science research with robust software engineering.",
        "companies": [
            {"name": "Google", "salary": "₹18–35 LPA", "details": "Optimizing large-scale ML pipelines for Google Cloud AI Platform."},
            {"name": "NVIDIA", "salary": "₹15–30 LPA", "details": "Fine-tuning hardware-optimized ML models for embedded chips in Bengaluru R&D labs."},
            {"name": "Microsoft", "salary": "₹15–25 LPA", "details": "Designing ML features for Azure Cognitive Services in Hyderabad."},
            {"name": "OpenAI", "salary": "₹40+ LPA", "details": "Training and evaluating next-generation foundation models."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Establish sound mathematical foundations in Linear Algebra, Vector Calculus, Probability, and Statistics."},
            {"phase": "Phase 2", "description": "Code standard classifiers (SVMs, Decision Trees) from scratch and master Scikit-learn."},
            {"phase": "Phase 3", "description": "Implement MLOps protocols, containerized deployments with Docker, and data pipeline versioning with DVC."}
        ],
        "courses": [
            {"name": "Machine Learning Course by Andrew Ng", "link": "https://www.coursera.org/specializations/machine-learning-introduction"},
            {"name": "Kaggle Machine Learning Track", "link": "https://www.kaggle.com/learn"}
        ]
    },
    "deep_learning_engineer": {
        "name": "Deep Learning Engineer",
        "domain": "AI / ML",
        "core_skills": ["Python", "TensorFlow", "PyTorch"],
        "extra_skills": ["Deep Learning", "NumPy", "CUDA"],
        "package": "₹10–28 LPA",
        "description": "Designs and trains deep neural network architectures for complex pattern recognition, generative models, and reinforcement learning systems.",
        "companies": [
            {"name": "Google", "salary": "₹18–35 LPA", "details": "Researching novel neural architectures for DeepMind India collaborations."},
            {"name": "NVIDIA", "salary": "₹15–30 LPA", "details": "Developing GPU-accelerated deep learning frameworks and model optimization."},
            {"name": "OpenAI", "salary": "₹40+ LPA", "details": "Training frontier deep learning models at unprecedented scale."},
            {"name": "Microsoft", "salary": "₹15–25 LPA", "details": "Building deep learning features for Azure AI and Copilot products."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Master Python, linear algebra, and probability theory fundamentals."},
            {"phase": "Phase 2", "description": "Study CNNs, RNNs, Transformers, and train models in TensorFlow/PyTorch."},
            {"phase": "Phase 3", "description": "Optimize training with mixed precision, distributed training, and deploy to production."}
        ],
        "courses": [
            {"name": "Deep Learning Specialization by deeplearning.ai", "link": "https://www.coursera.org/specializations/deep-learning"},
            {"name": "Fast.ai Practical Deep Learning for Coders", "link": "https://course.fast.ai/"}
        ]
    },

    # ── Data Science Domain ──
    "data_scientist": {
        "name": "Data Scientist",
        "domain": "Data Science",
        "core_skills": ["Python", "SQL", "Pandas"],
        "extra_skills": ["Statistics", "Power BI", "NumPy", "Scikit-learn"],
        "package": "₹6–18 LPA",
        "description": "Analyzes vast datasets to discover strategic insights, compiles BI dashboards, and creates regression and predictive modeling tools.",
        "companies": [
            {"name": "Deloitte", "salary": "₹6–10 LPA", "details": "Building predictive analytics models for financial consulting clients."},
            {"name": "Accenture", "salary": "₹5–9 LPA", "details": "Developing data-driven transformation strategies for enterprise clients."},
            {"name": "IBM", "salary": "₹5–12 LPA", "details": "Creating Watson AI-powered analytics dashboards and solutions."},
            {"name": "PwC", "salary": "₹6–10 LPA", "details": "Delivering data science advisory and risk analytics for global clients."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Learn database querying with SQL (joins, subqueries, partitions) and basic scripting in Python."},
            {"phase": "Phase 2", "description": "Deep dive into Exploratory Data Analysis using Pandas, Seaborn, and build Power BI visualizations."},
            {"phase": "Phase 3", "description": "Build regressions, statistical tests (A/B testing), and deliver actionable presentations."}
        ],
        "courses": [
            {"name": "Google Data Analytics Certificate", "link": "https://www.coursera.org/professional-certificates/google-data-analytics"},
            {"name": "SQL for Data Science by UC Davis", "link": "https://www.coursera.org/learn/sql-for-data-science"}
        ]
    },
    "data_analyst": {
        "name": "Data Analyst",
        "domain": "Data Science",
        "core_skills": ["Python", "SQL", "Pandas"],
        "extra_skills": ["Power BI", "Statistics", "NumPy"],
        "package": "₹4–12 LPA",
        "description": "Performs diagnostic analytics, cleans and structures business records, and maintains corporate SQL reporting databases.",
        "companies": [
            {"name": "Deloitte", "salary": "₹6–10 LPA", "details": "Structuring client reporting databases and compliance analytics."},
            {"name": "Accenture", "salary": "₹5–9 LPA", "details": "Building automated BI reports and data pipelines for clients."},
            {"name": "IBM", "salary": "₹5–12 LPA", "details": "Developing interactive analytics dashboards using Watson Studio."},
            {"name": "PwC", "salary": "₹6–10 LPA", "details": "Creating financial data models and audit analytics tools."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Establish solid spreadsheet analytics skills (Excel VLOOKUP, Pivots) and learn SQL basics."},
            {"phase": "Phase 2", "description": "Master Python pandas scripts to automate tabular data processing and cleanup."},
            {"phase": "Phase 3", "description": "Develop standard interactive dashboards in Power BI or Tableau for business reporting."}
        ],
        "courses": [
            {"name": "IBM Data Analyst Professional Certificate", "link": "https://www.coursera.org/professional-certificates/ibm-data-analyst"},
            {"name": "Data Analysis with Python (freeCodeCamp)", "link": "https://www.freecodecamp.org/learn/data-analysis-with-python/"}
        ]
    },

    # ── NLP / Generative AI Domain ──
    "nlp_engineer": {
        "name": "NLP Engineer",
        "domain": "NLP / Generative AI",
        "core_skills": ["Python", "Hugging Face", "Transformers"],
        "extra_skills": ["PyTorch", "TensorFlow", "Statistics"],
        "package": "₹10–25 LPA",
        "description": "Builds NLP systems, structures sentiment analysis blocks, fine-tunes custom encoders, and integrates speech-to-text nodes.",
        "companies": [
            {"name": "Anthropic", "salary": "₹25–50 LPA", "details": "Researching AI safety and building Constitutional AI language models."},
            {"name": "Cohere", "salary": "₹20–40 LPA", "details": "Developing enterprise NLP APIs and retrieval-augmented generation systems."},
            {"name": "OpenAI", "salary": "₹40+ LPA", "details": "Training and fine-tuning GPT-class language models."},
            {"name": "Hugging Face", "salary": "₹15–30 LPA", "details": "Building open-source NLP tools and model hubs."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Learn text processing, Regex patterns, tokenizations, and TF-IDF/Word2Vec vector representations."},
            {"phase": "Phase 2", "description": "Master Recurrent Neural Networks (LSTMs, GRUs) and sequence models."},
            {"phase": "Phase 3", "description": "Implement transformer classification models using Hugging Face datasets and PyTorch."}
        ],
        "courses": [
            {"name": "Natural Language Processing Specialization by deeplearning.ai", "link": "https://www.coursera.org/specializations/natural-language-processing"},
            {"name": "Hugging Face NLP Course", "link": "https://huggingface.co/learn/nlp-course"}
        ]
    },
    "llm_engineer": {
        "name": "LLM Engineer",
        "domain": "NLP / Generative AI",
        "core_skills": ["Python", "Hugging Face", "Transformers"],
        "extra_skills": ["LLMs", "Prompt Engineering", "LangChain"],
        "package": "₹12–30 LPA",
        "description": "Fine-tunes large language models, structures vector database schemas, and deploys model serving infrastructure for production applications.",
        "companies": [
            {"name": "Anthropic", "salary": "₹25–50 LPA", "details": "Fine-tuning Claude models and developing RLHF pipelines."},
            {"name": "Cohere", "salary": "₹20–40 LPA", "details": "Building and optimizing enterprise-grade language model APIs."},
            {"name": "OpenAI", "salary": "₹40+ LPA", "details": "Scaling inference infrastructure for GPT models."},
            {"name": "Hugging Face", "salary": "₹15–30 LPA", "details": "Building open-source LLM training and deployment tools."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Master Regex, Tokenizers, Word Embeddings (Word2Vec, GloVe), and standard Recurrent Neural Networks."},
            {"phase": "Phase 2", "description": "Utilize PyTorch and Hugging Face to load and fine-tune Transformer blocks (BERT, RoBERTa)."},
            {"phase": "Phase 3", "description": "Optimize inference models using quantization methods and build RAG pipelines with LangChain."}
        ],
        "courses": [
            {"name": "Stanford CS224N: NLP with Deep Learning", "link": "https://web.stanford.edu/class/cs224n/"},
            {"name": "LangChain Academy", "link": "https://academy.langchain.com/"}
        ]
    },

    # ── Computer Vision Domain ──
    "computer_vision_engineer": {
        "name": "Computer Vision Engineer",
        "domain": "Computer Vision",
        "core_skills": ["Python", "OpenCV", "TensorFlow"],
        "extra_skills": ["Image Processing", "PyTorch", "C++"],
        "package": "₹8–22 LPA",
        "description": "Processes digital imagery to recognize patterns. Works on facial recognition, object detection pipelines, and medical scans segmentations.",
        "companies": [
            {"name": "Meta", "salary": "₹20–40 LPA", "details": "Building visual AI systems for metaverse and social media applications."},
            {"name": "Apple", "salary": "₹18–35 LPA", "details": "Developing computer vision features for iOS and AR/VR products."},
            {"name": "Qualcomm", "salary": "₹12–25 LPA", "details": "Optimizing on-device vision models for mobile chipsets."},
            {"name": "NVIDIA", "salary": "₹15–30 LPA", "details": "Building GPU-accelerated computer vision pipelines and edge AI solutions."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Understand digital image structures, spatial filters, color channels, and core OpenCV algorithms."},
            {"phase": "Phase 2", "description": "Implement Convolutional Neural Networks (CNNs) and study object detection algorithms like YOLO."},
            {"phase": "Phase 3", "description": "Deploy deep vision models on edge compute devices using OpenVINO or ONNX runtimes."}
        ],
        "courses": [
            {"name": "OpenCV Basics by OpenCV.org", "link": "https://opencv.org/university/free-opencv-courses/"},
            {"name": "Introduction to Computer Vision by Georgia Tech", "link": "https://www.udacity.com/course/introduction-to-computer-vision--ud810"}
        ]
    },

    # ── Robotics Engineering Domain ──
    "robotics_engineer": {
        "name": "Robotics Engineer",
        "domain": "Robotics Engineering",
        "core_skills": ["ROS", "Python", "Arduino"],
        "extra_skills": ["C++", "Raspberry Pi", "Computer Vision"],
        "package": "₹5–15 LPA",
        "description": "Coordinates mechanical arm dynamics, drafts robotic kinematic equations, and establishes telemetry interfaces for automated systems.",
        "companies": [
            {"name": "ABB", "salary": "₹5–10 LPA", "details": "Programming industrial robotic arms and control systems for manufacturing."},
            {"name": "Bosch", "salary": "₹6–12 LPA", "details": "Developing robotics solutions for automotive assembly and IoT integration."},
            {"name": "Siemens", "salary": "₹6–11 LPA", "details": "Building automation and robotics systems for smart factory environments."},
            {"name": "KUKA", "salary": "₹6–12 LPA", "details": "Designing collaborative robot programming and motion planning systems."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Master Python and C++ fundamentals, with focus on kinematics and geometry."},
            {"phase": "Phase 2", "description": "Dive deep into Robot Operating System (ROS) and hardware integration with Arduino."},
            {"phase": "Phase 3", "description": "Build autonomous navigation simulations and integrate sensor arrays."}
        ],
        "courses": [
            {"name": "Robotics Specialization by University of Pennsylvania", "link": "https://www.coursera.org/specializations/robotics"},
            {"name": "ROS 2 Basics (C++ / Python) Course", "link": "https://www.constructsim.com/"}
        ]
    },
    "robotics_developer": {
        "name": "Robotics Developer",
        "domain": "Robotics Engineering",
        "core_skills": ["ROS", "Python", "Arduino"],
        "extra_skills": ["Raspberry Pi", "Sensors", "Embedded Systems"],
        "package": "₹5–12 LPA",
        "description": "Programs microcontroller logic, configures Raspberry Pi telemetry nodes, and links sensors to ROS publisher pipelines.",
        "companies": [
            {"name": "ABB", "salary": "₹5–10 LPA", "details": "Developing embedded robotics firmware for industrial controllers."},
            {"name": "Bosch", "salary": "₹6–12 LPA", "details": "Programming sensor polling loops on automated guided vehicles."},
            {"name": "Siemens", "salary": "₹6–11 LPA", "details": "Writing ROS communication bridges for smart manufacturing systems."},
            {"name": "KUKA", "salary": "₹6–12 LPA", "details": "Building robot control interfaces and calibration scripts."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Learn circuit design basics, C programming, and program Arduino boards."},
            {"phase": "Phase 2", "description": "Set up Linux systems on Raspberry Pi, learn Python socket scripting, and install ROS."},
            {"phase": "Phase 3", "description": "Write publisher-subscriber scripts mapping raw hardware pins to standard ROS messages."}
        ],
        "courses": [
            {"name": "Arduino Robotics Course (Udemy)", "link": "https://www.udemy.com/course/arduino-robotics/"},
            {"name": "Raspberry Pi Integration Tutorials", "link": "https://www.raspberrypi.com/documentation/computers/getting-started.html"}
        ]
    },

    # ── Autonomous Systems ──
    "autonomous_systems_engineer": {
        "name": "Autonomous Systems Engineer",
        "domain": "Robotics Engineering",
        "core_skills": ["ROS", "SLAM", "OpenCV"],
        "extra_skills": ["Motion Planning", "C++", "Python"],
        "package": "₹10–30 LPA",
        "description": "Develops navigation algorithms, sensor-fusion nodes, and pathfinders for self-driving vehicles and autonomous rovers.",
        "companies": [
            {"name": "ABB", "salary": "₹5–10 LPA", "details": "Developing autonomous mobile robot navigation for warehouse logistics."},
            {"name": "Bosch", "salary": "₹6–12 LPA", "details": "Building ADAS sensor fusion algorithms for autonomous driving features."},
            {"name": "Siemens", "salary": "₹6–11 LPA", "details": "Creating autonomous inspection robots for industrial environments."},
            {"name": "KUKA", "salary": "₹6–12 LPA", "details": "Designing path planning and obstacle avoidance for collaborative robots."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Become proficient in modern C++ and Python, focusing on memory management and high-speed data types."},
            {"phase": "Phase 2", "description": "Implement Publisher-Subscriber architectures in ROS 2, and handle sensor inputs (LiDAR/Camera)."},
            {"phase": "Phase 3", "description": "Code SLAM map generation, obstacle classifiers, and pathfinders (A*, Dynamic Window Approach)."}
        ],
        "courses": [
            {"name": "Self-Driving Cars Specialization by University of Toronto", "link": "https://www.coursera.org/specializations/self-driving-cars"},
            {"name": "ROS 2 Navigation (Nav2) Tutorials", "link": "https://navigation.ros.org/"}
        ]
    },

    # ── Industrial Automation Domain ──
    "automation_engineer": {
        "name": "Automation Engineer",
        "domain": "Industrial Automation",
        "core_skills": ["PLC", "SCADA", "MATLAB"],
        "extra_skills": ["Python", "Sensors", "Arduino"],
        "package": "₹4–12 LPA",
        "description": "Programs assembly line logic, SCADA tracking hubs, and configures automated sensor grids for factories and industrial plants.",
        "companies": [
            {"name": "ABB", "salary": "₹5–10 LPA", "details": "Configuring SCADA telemetry and smart sensor interfaces for steel manufacturing."},
            {"name": "Bosch", "salary": "₹6–12 LPA", "details": "Programming PLC systems for automotive assembly lines."},
            {"name": "Siemens", "salary": "₹6–11 LPA", "details": "Programming PLC loops for industrial automation plants in Chennai."},
            {"name": "KUKA", "salary": "₹6–12 LPA", "details": "Integrating industrial automation controls with robotic systems."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Understand electrical schematics, ladder logic programming, and PLC microcontrollers wiring."},
            {"phase": "Phase 2", "description": "Configure SCADA operator dashboards and network communication rules (Modbus/Profibus)."},
            {"phase": "Phase 3", "description": "Run system dynamics modeling in MATLAB/Simulink and calibrate sensor arrays."}
        ],
        "courses": [
            {"name": "PLC Programming Basics (Udemy)", "link": "https://www.udemy.com/course/plc-programming-basics-for-beginners/"},
            {"name": "Control Systems Specialization by NPTEL India", "link": "https://nptel.ac.in/"}
        ]
    },

    # ── Mechatronics Domain ──
    "robotics_designer": {
        "name": "Robotics Designer",
        "domain": "Mechatronics",
        "core_skills": ["CAD", "ROS", "Arduino"],
        "extra_skills": ["Python", "Raspberry Pi", "Designing"],
        "package": "₹5–14 LPA",
        "description": "Bridges mechanical kinematics and design aesthetics. Models robotic arms, humanoid shells, and automated storage grids.",
        "companies": [
            {"name": "ABB", "salary": "₹5–10 LPA", "details": "Designing structural components for industrial robotic manipulators."},
            {"name": "Bosch", "salary": "₹6–12 LPA", "details": "Creating 3D models and prototypes for collaborative robot systems."},
            {"name": "Siemens", "salary": "₹6–11 LPA", "details": "Modeling digital twin robotic systems in NX CAD environment."},
            {"name": "KUKA", "salary": "₹6–12 LPA", "details": "Designing robot end-effectors and gripper mechanisms."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Learn 3D CAD modeling (SolidWorks, Fusion 360) and structural mechanics/materials selector."},
            {"phase": "Phase 2", "description": "Write Python scripts to automate coordinates computation and run kinematics scripts."},
            {"phase": "Phase 3", "description": "Learn basic circuit controls with Arduino and test structural prototypes using 3D printers."}
        ],
        "courses": [
            {"name": "Autodesk Fusion 360 Certification", "link": "https://www.autodesk.com/certification/learning-pathways/fusion-360-mechanical-design"},
            {"name": "Robotics Specialization by University of Pennsylvania", "link": "https://www.coursera.org/specializations/robotics"}
        ]
    },
    "mechatronics_engineer": {
        "name": "Mechatronics Engineer",
        "domain": "Mechatronics",
        "core_skills": ["CAD", "ROS", "Arduino"],
        "extra_skills": ["MATLAB", "Sensors", "Embedded Systems"],
        "package": "₹5–14 LPA",
        "description": "Integrates mechanical systems, electronic controllers, and sensor loops to build autonomous smart machines.",
        "companies": [
            {"name": "ABB", "salary": "₹5–10 LPA", "details": "Building mechatronic actuators and feedback control systems."},
            {"name": "Bosch", "salary": "₹6–12 LPA", "details": "Developing electro-mechanical sensor fusion for automotive systems."},
            {"name": "Siemens", "salary": "₹6–11 LPA", "details": "Designing mechatronic control loops for smart factory equipment."},
            {"name": "KUKA", "salary": "₹6–12 LPA", "details": "Integrating servo motors and encoders with robot control firmware."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Model physical structures in 3D CAD, study stress limits, and analyze materials properties."},
            {"phase": "Phase 2", "description": "Simulate electronic control loops (PID parameters) in MATLAB/Simulink."},
            {"phase": "Phase 3", "description": "Integrate actuators, feedback encoders, and microcontrollers to compile working mechatronics rigs."}
        ],
        "courses": [
            {"name": "Mechatronics Foundations by NPTEL India", "link": "https://nptel.ac.in/"},
            {"name": "Actuators and Control Systems (Udemy)", "link": "https://www.udemy.com/"}
        ]
    },

    # ── Edge AI / Embedded Domain ──
    "edge_ai_engineer": {
        "name": "Edge AI Engineer",
        "domain": "Embedded AI",
        "core_skills": ["TinyML", "Embedded C", "IoT"],
        "extra_skills": ["Python", "Sensors", "Raspberry Pi"],
        "package": "₹8–20 LPA",
        "description": "Deploys machine learning models onto resource-constrained embedded systems and microcontrollers using TinyML.",
        "companies": [
            {"name": "Qualcomm", "salary": "₹12–25 LPA", "details": "Optimizing neural processing unit firmware for mobile AI chipsets."},
            {"name": "NVIDIA", "salary": "₹15–30 LPA", "details": "Porting optimized deep learning models onto Jetson edge compute platforms."},
            {"name": "Apple", "salary": "₹18–35 LPA", "details": "Building on-device ML features for Apple Neural Engine."},
            {"name": "Meta", "salary": "₹20–40 LPA", "details": "Developing edge AI for AR/VR wearable computing devices."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Master Embedded C programming, registers, clock gates, timers, and interrupts."},
            {"phase": "Phase 2", "description": "Study TensorFlow Lite for Microcontrollers and quantize neural weights from float32 to int8."},
            {"phase": "Phase 3", "description": "Deploy TinyML models onto Cortex-M microcontrollers to classify sensor inputs on-device."}
        ],
        "courses": [
            {"name": "TinyML Specialization by Harvard University", "link": "https://www.edx.org/learn/machine-learning/harvard-university-introduction-to-tinyml"},
            {"name": "Embedded Systems Course (NPTEL)", "link": "https://nptel.ac.in/"}
        ]
    },
    "embedded_ai_engineer": {
        "name": "Embedded AI Engineer",
        "domain": "Embedded AI",
        "core_skills": ["TinyML", "Embedded C", "IoT"],
        "extra_skills": ["Python", "C++", "Sensors"],
        "package": "₹8–20 LPA",
        "description": "Programs embedded microcontrollers, optimizes neural weights, and deploys local inference scripts directly onto chips.",
        "companies": [
            {"name": "Qualcomm", "salary": "₹12–25 LPA", "details": "Developing NPU compiler templates for on-device AI inference."},
            {"name": "NVIDIA", "salary": "₹15–30 LPA", "details": "Porting neural models onto NVIDIA edge chips in Bengaluru."},
            {"name": "Apple", "salary": "₹18–35 LPA", "details": "Optimizing Core ML models for efficient on-device execution."},
            {"name": "Meta", "salary": "₹20–40 LPA", "details": "Building embedded AI systems for next-gen smart glasses."}
        ],
        "roadmap": [
            {"phase": "Phase 1", "description": "Master C programming, bitwise operations, memory allocation rules, and hardware registers."},
            {"phase": "Phase 2", "description": "Learn standard ML model structures in Python and use TensorFlow Lite compilation tools."},
            {"phase": "Phase 3", "description": "Deploy quantized models on ARM Cortex-M and RISC-V microcontrollers."}
        ],
        "courses": [
            {"name": "Introduction to TinyML by Harvard University", "link": "https://www.edx.org/learn/machine-learning/harvard-university-introduction-to-tinyml"},
            {"name": "Embedded Systems Specialization by NPTEL", "link": "https://nptel.ac.in/"}
        ]
    },
}


# ─────────────────────────────────────────────────────────────
# DOMAIN → COMPANIES LOOKUP
# ─────────────────────────────────────────────────────────────

DOMAIN_COMPANIES = {
    "AI / ML": [
        {"name": "Google", "salary": "₹18–35 LPA"},
        {"name": "Microsoft", "salary": "₹15–25 LPA"},
        {"name": "OpenAI", "salary": "₹40+ LPA"},
        {"name": "NVIDIA", "salary": "₹15–30 LPA"},
    ],
    "Data Science": [
        {"name": "Deloitte", "salary": "₹6–10 LPA"},
        {"name": "Accenture", "salary": "₹5–9 LPA"},
        {"name": "IBM", "salary": "₹5–12 LPA"},
        {"name": "PwC", "salary": "₹6–10 LPA"},
    ],
    "NLP / Generative AI": [
        {"name": "Anthropic", "salary": "₹25–50 LPA"},
        {"name": "Cohere", "salary": "₹20–40 LPA"},
        {"name": "OpenAI", "salary": "₹40+ LPA"},
        {"name": "Hugging Face", "salary": "₹15–30 LPA"},
    ],
    "Computer Vision": [
        {"name": "Meta", "salary": "₹20–40 LPA"},
        {"name": "Apple", "salary": "₹18–35 LPA"},
        {"name": "Qualcomm", "salary": "₹12–25 LPA"},
        {"name": "NVIDIA", "salary": "₹15–30 LPA"},
    ],
    "Robotics Engineering": [
        {"name": "ABB", "salary": "₹5–10 LPA"},
        {"name": "Bosch", "salary": "₹6–12 LPA"},
        {"name": "Siemens", "salary": "₹6–11 LPA"},
        {"name": "KUKA", "salary": "₹6–12 LPA"},
    ],
}


# ─────────────────────────────────────────────────────────────
# SKILL KEYWORD NORMALIZATION MAP (for resume parsing)
# ─────────────────────────────────────────────────────────────

SKILL_NORMALIZE = {
    "python": "Python", "tensorflow": "TensorFlow", "pytorch": "PyTorch",
    "sql": "SQL", "pandas": "Pandas", "hugging face": "Hugging Face",
    "huggingface": "Hugging Face", "transformers": "Transformers",
    "opencv": "OpenCV", "ros": "ROS", "arduino": "Arduino", "slam": "SLAM",
    "plc": "PLC", "scada": "SCADA", "matlab": "MATLAB", "cad": "CAD",
    "tinyml": "TinyML", "embedded c": "Embedded C", "embedded": "Embedded C",
    "iot": "IoT", "machine learning": "Machine Learning",
    "deep learning": "Deep Learning", "scikit-learn": "Scikit-learn",
    "scikit": "Scikit-learn", "statistics": "Statistics", "stats": "Statistics",
    "numpy": "NumPy", "power bi": "Power BI", "powerbi": "Power BI",
    "image processing": "Image Processing", "llms": "LLMs", "llm": "LLMs",
    "langchain": "LangChain", "prompt engineering": "Prompt Engineering",
    "prompt": "Prompt Engineering", "raspberry pi": "Raspberry Pi",
    "raspi": "Raspberry Pi", "sensors": "Sensors",
    "motion planning": "Motion Planning", "c++": "C++", "cpp": "C++",
    "designing": "Designing", "figma": "Figma", "cuda": "CUDA",
}
