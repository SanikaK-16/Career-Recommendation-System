# 🎓 Course & Career Recommender System

A personalized academic and career guidance web application that helps students explore suitable courses and career opportunities based on their academic performance, interests, hobbies, and activities.

The system uses a **rule-based weighted recommendation approach** to evaluate course compatibility and display the top three recommended courses.

---

## 📌 Project Overview

Choosing the right academic course and career path can be challenging for students, especially when they are unsure about their interests, strengths, and available opportunities.

The **Course & Career Recommender System** aims to make this process easier by providing personalized course suggestions based on individual student information.

Students can enter their academic marks, select their interests, and optionally provide hobbies or extracurricular activities. The application processes these inputs and evaluates available courses using interest matching and academic performance.

Based on the calculated compatibility scores, the system ranks eligible courses and displays the top three recommendations along with relevant course details and possible career opportunities.

It also provides additional guidance related to educational streams, hobbies, activities, and course roadmaps.

---

## ✨ Key Features

### 1. Personalized Course Recommendations
- Accepts student academic marks and personal interests.
- Evaluates available courses based on individual inputs.
- Displays the top three recommended courses.
- Provides a compatibility score for each recommendation.

### 2. Interest-Based Matching
- Compares selected student interests with the interests associated with each course.
- Calculates an interest match percentage.
- Helps identify courses that align with the student's preferences.

### 3. Academic Performance Analysis
- Accepts marks in six academic subjects.
- Identifies subjects relevant to each course.
- Calculates an academic performance score using the relevant subject marks.

### 4. Weighted Recommendation Scoring
Combines interest compatibility and academic performance to calculate a final recommendation score.

### 5. Detailed Course Information
For each recommended course, the application displays:
- Course name
- Course description
- Relevant academic subjects
- Matched interests
- Interest match score
- Academic performance score
- Possible career opportunities

### 6. Stream Guidance
Provides educational stream-related information to help students explore possible academic directions after Class 10.

### 7. Hobby and Activity-Based Guidance
Allows students to provide hobbies and activities, which are mapped to relevant interest keywords to support additional guidance.

### 8. Course Roadmaps
Provides course-related roadmap information to help students explore possible learning directions.

---

## ⚙️ How the Recommendation System Works

The application uses a **rule-based weighted scoring algorithm** rather than a trained machine learning model.

It evaluates each course using two factors:

### 1. Interest Match Score

The student's selected interests are compared with the interests associated with a particular course.

**Formula:**

```text
Interest Match Score =
(Number of Matched Interests / Total Interests
Associated with the Course) × 100
```

A higher score indicates a stronger match between the student's interests and the course.

### 2. Academic Performance Score

The system identifies the academic subjects relevant to a course and calculates the average marks obtained by the student in those subjects.

**Formula:**

```text
Academic Performance Score =
Average Marks in Relevant Subjects
```

### 3. Final Recommendation Score

Both scores are combined using predefined weights:

- Interest Match: 65%
- Academic Performance: 35%

**Final Formula:**

```text
Final Recommendation Score =
(0.65 × Interest Match Score) +
(0.35 × Academic Performance Score)
```

### 4. Course Ranking

The system:
1. Evaluates the available course profiles.
2. Calculates interest match and academic performance scores.
3. Combines both scores using the weighted formula.
4. Excludes courses with no matching interests.
5. Ranks the remaining eligible courses.
6. Displays the top three recommendations.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language and recommendation logic |
| Streamlit | Interactive web application interface |
| Python Lists and Dictionaries | Course information and guidance data |
| Rule-Based Weighted Scoring | Course compatibility calculation and ranking |

---

## 📂 Project Structure

```text
Course-Career-Recommender-System/
│
├── app.py
│   └── Main Streamlit application and recommendation logic
│
├── guidance_data.py
│   └── Additional course profiles and guidance information
│
├── guidance_ui.py
│   └── User interface components for additional guidance
│
├── requirements.txt
│   └── Project dependencies
│
└── README.md
    └── Project documentation
```

The application contains approximately **20 course profiles**:
- 8 base course profiles in `app.py`.
- 12 additional course profiles in `guidance_data.py`.

Course information is maintained within the application using Python data structures.

---

## 🚀 Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

Make sure the following are installed:

- Python 3.9 or later
- pip (Python package installer)
- Visual Studio Code or any Python-compatible IDE

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project Folder

```bash
cd Course-Career-Recommender-System
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser. If it does not open automatically, use the local URL displayed in the terminal.

---

## 🖥️ Application Workflow

```text
        Start Application
               |
               v
       Enter Academic Marks
               |
               v
        Select Interests
               |
               v
      Add Optional Hobbies
         and Activities
               |
               v
       Process Student Data
               |
               v
       Calculate Interest
          Match Score
               |
               v
       Calculate Academic
         Performance Score
               |
               v
       Calculate Weighted
       Recommendation Score
               |
               v
       Rank Eligible Courses
               |
               v
       Display Top 3 Courses
               |
               v
      Explore Career Details
       and Additional Guidance
```

---

## 📊 Expected Output

After submitting the required student information, the application displays:

- Three recommended courses ranked according to their calculated scores.
- Compatibility scores for the recommended courses.
- Interest matching details.
- Academic performance scores.
- Relevant subjects and course descriptions.
- Possible career opportunities.

Students can also explore the additional stream guidance, hobby/activity-based guidance, and course roadmaps available in the application.

---

## 🧪 Testing

The application can be functionally tested using different combinations of student inputs.

| Test Scenario | Expected Behaviour |
|---|---|
| Student selects relevant interests | Courses with matching interests are considered |
| Student enters different academic marks | Academic scores reflect the relevant subject marks |
| Student changes selected interests | Course matching and ranking may change |
| Student provides hobbies and activities | Additional guidance uses the available mappings |
| Eligible courses are available | Top three recommendations are displayed |
| No eligible course matches | No unsupported recommendation should be presented |

These are functional test scenarios, not measured machine learning evaluation results.

---

## ⚠️ Limitations

- Recommendations depend on predefined course profiles and interest mappings.
- The scoring weights are fixed at 65% interest match and 35% academic performance.
- The system does not currently use a trained machine learning model.
- Compatibility scores are indicative and should not be treated as validated aptitude measurements.
- Recommendations are limited to the courses available in the application.
- The application is intended to support academic exploration and does not replace professional career counselling.

---

## 🔮 Future Scope

The project can be enhanced through:

- Adding more academic courses and career profiles.
- Expanding course and subject information.
- Introducing student accounts and recommendation history.
- Adding course comparison functionality.
- Integrating validated aptitude assessment tools.
- Exploring machine learning-based recommendation methods.
- Improving personalization through additional student preferences.
- Deploying the application for wider public access.

---

## 🎯 Project Objective

The main goal of this project is to make academic and career exploration more accessible by helping students understand how their interests and academic performance relate to different courses and career opportunities.

The system provides a simple, interactive starting point for making more informed academic choices.

---

## 👩‍💻 Developer

**Developed as an Individual Academic Project**

- **Project Name:** Course & Career Recommender System
- **Domain:** Educational Technology / Career Guidance
- **Programming Language:** Python
- **Framework:** Streamlit

---

## 📄 License

This project is developed for academic and educational purposes.