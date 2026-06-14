
import os
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")


def get_jobs(job, location, experience):

    jobs = [

        {
            "title": "Data Scientist",
            "company": "Infosys",
            "location": "Bangalore",
            "salary": "8 LPA",
            "description": "Python SQL Machine Learning Data Analysis Pandas NumPy Statistics Power BI",
            "redirect_url": "https://www.infosys.com"
        },

        {
            "title": "Machine Learning Engineer",
            "company": "TCS",
            "location": "Bangalore",
            "salary": "10 LPA",
            "description": "Machine Learning Deep Learning Python TensorFlow Scikit-learn NLP",
            "redirect_url": "https://www.tcs.com"
        },

        {
            "title": "AI Engineer",
            "company": "Wipro",
            "location": "Bangalore",
            "salary": "9 LPA",
            "description": "Artificial Intelligence Python NLP Computer Vision Deep Learning",
            "redirect_url": "https://www.wipro.com"
        },

        {
            "title": "Python Developer",
            "company": "Accenture",
            "location": "Bangalore",
            "salary": "7 LPA",
            "description": "Python Django Flask REST API SQL Git",
            "redirect_url": "https://www.accenture.com"
        },

        {
            "title": "Business Intelligence Analyst",
            "company": "Cognizant",
            "location": "Bangalore",
            "salary": "6 LPA",
            "description": "Power BI Excel SQL Dashboard Reporting Analytics",
            "redirect_url": "https://www.cognizant.com"
        },

        {
            "title": "Data Analyst",
            "company": "Capgemini",
            "location": "Bangalore",
            "salary": "7 LPA",
            "description": "SQL Excel Power BI Data Visualization Analytics Reporting",
            "redirect_url": "https://www.capgemini.com"
        },

        {
            "title": "AI Developer",
            "company": "IBM",
            "location": "Bangalore",
            "salary": "12 LPA",
            "description": "Python NLP Machine Learning Deep Learning TensorFlow",
            "redirect_url": "https://www.ibm.com"
        },

        {
            "title": "Business Analyst",
            "company": "Deloitte",
            "location": "Bangalore",
            "salary": "8 LPA",
            "description": "Excel SQL Power BI Analytics Communication Reporting",
            "redirect_url": "https://www.deloitte.com"
        },

        {
            "title": "Software Engineer",
            "company": "HCL Technologies",
            "location": "Bangalore",
            "salary": "8 LPA",
            "description": "Java Python SQL Data Structures Algorithms OOP",
            "redirect_url": "https://www.hcltech.com"
        },

        {
            "title": "NLP Engineer",
            "company": "Tech Mahindra",
            "location": "Bangalore",
            "salary": "11 LPA",
            "description": "Python NLP Transformers Deep Learning Machine Learning",
            "redirect_url": "https://www.techmahindra.com"
        }

    ]

    return jobs

