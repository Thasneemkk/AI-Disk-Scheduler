.

🧠 AI-Based Disk Scheduling Simulator

An interactive Streamlit web application that simulates classical Disk Scheduling Algorithms and uses Artificial Intelligence (Decision Tree) to automatically choose the most suitable algorithm based on input conditions.

📌 Features

📀 Disk Scheduling Algorithms:

FCFS (First Come First Serve)

SSTF (Shortest Seek Time First)

SCAN (Elevator Algorithm)

C-SCAN (Circular SCAN)

🤖 AI-based algorithm selection using Decision Tree

📊 Graphical visualization of disk head movement

🌙 Dark mode friendly UI

🖥️ Simple and interactive web interface

🛠️ Technologies Used

Python 3

Streamlit – Web UI

Matplotlib – Graph plotting

NumPy – Numerical operations

Scikit-learn – Decision Tree (AI model)

📂 Project Structure
AI-Disk-Scheduling/
│
├── ai_disk_scheduling.py   
├── README.md               
└── requirements.txt        

⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/deepanshu1127-maker/AI-Disk-Scheduling.git
cd AI-Disk-Scheduling

2️⃣ Install dependencies
pip install streamlit matplotlib numpy scikit-learn

▶️ How to Run the Project
streamlit run ai_disk_scheduling.py


The application will open automatically in your browser.

🧪 Input Format

Disk Requests:
Comma-separated integers
Example:

98,183,37,122,14,124,65,67


Initial Head Position:
Integer value (e.g., 53)

Disk Size:
Total number of disk tracks (e.g., 200)

📊 Output

Selected scheduling algorithm

Total seek time

Seek sequence

Disk head movement graph

🤖 AI Algorithm Selection

The AI model uses:

Number of disk requests

Disk size

to predict the best scheduling algorithm using a Decision Tree Classifier.

🎓 Academic Use

This project is suitable for:

Operating Systems Practical

Disk Scheduling Demonstrations

Mini Project / AI + OS Integration

Streamlit-based Python Projects

🚀 Future Enhancements

Animated disk head movement

Comparison graph of all algorithms

Improved AI model using real datasets

Mobile-responsive UI

Export results as PDF

👨‍💻 Author

Deepanshu Yadav
B.Tech Computer Science Student

📜 License

This project is for educational purposes only.