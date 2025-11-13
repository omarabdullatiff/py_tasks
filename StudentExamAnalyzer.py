import random
import datetime as dt
import numpy as np
import smtplib
from email.message import EmailMessage

# ----------------------------
# Step 1: Generate random exam scores
# ----------------------------
num_students = 50
exam_scores = [random.randint(0, 60) for _ in range(num_students)]

# Save student scores to text file
with open("student_scores.txt", "w") as f:
    for i, score in enumerate(exam_scores, 1):
        f.write(f"student_{i} : {score}\n")

# ----------------------------
# Step 2: Analyze the scores
# ----------------------------
scores = []
with open("student_scores.txt", "r") as f:
    for line in f:
        scores.append(int(line.split(":")[1].strip()))

report_text = f"""
Exam Score Analysis Report
----------------------------
Report generated on: {dt.datetime.now()}
Number of Students: {num_students}
Highest Score: {max(scores)}
Lowest Score: {min(scores)}
Average Score: {np.mean(scores):.2f}
Median Score: {np.median(scores):.2f}
Standard Deviation: {np.std(scores):.2f}
"""

# Save report to text file
with open("report.txt", "w") as f:
    f.write(report_text)

# ----------------------------
# Step 3: Send report via email
# ----------------------------
def send_email_report(sender_email, sender_password, recipient_email, subject, body):
    msg = EmailMessage()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)

    print("Report sent successfully!")

# ----------------------------
# Step 4: Configure email info
# ----------------------------


SENDER_EMAIL = "xxx@gmail.com"
APP_PASSWORD = "xxxxxxxxxxxxxxx"
RECIPIENT_EMAIL = "xxx@gmail.com"
SUBJECT = "Student Exam Score Analysis Report"

send_email_report(SENDER_EMAIL, APP_PASSWORD, RECIPIENT_EMAIL, SUBJECT, report_text)
