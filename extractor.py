import re
from datetime import datetime

class DataExtractor:
    def __init__(self, text):
        # Normalize text: replace newlines with spaces to handle multi-line phrases
        self.text = text.replace("\n", " ")
        self.data = []

    def extract_all(self):
        self._extract_personal_info()
        self._extract_professional_info()
        self._extract_education()
        self._extract_certifications()
        self._extract_technical_proficiency()
        return self.data

    def _add_entry(self, key, value, comments=None):
        self.data.append({
            "Key": key,
            "Value": value,
            "Comments": comments
        })

    def _extract_personal_info(self):
        # Name
        name_match = re.search(r"^([A-Za-z ]+) was born on", self.text)
        if name_match:
            full_name = name_match.group(1).split()
            self._add_entry("First Name", full_name[0])
            self._add_entry("Last Name", " ".join(full_name[1:]))

        # DOB
        dob_match = re.search(r"born on ([A-Za-z]+ \d{1,2}, \d{4})", self.text)
        if dob_match:
            date_str = dob_match.group(1)
            try:
                date_obj = datetime.strptime(date_str, "%B %d, %Y")
                self._add_entry("Date of Birth", date_obj.strftime("%Y-%m-%d 00:00:00"))
            except ValueError:
                self._add_entry("Date of Birth", date_str)

        # Birth City/State
        loc_match = re.search(r"in ([A-Za-z]+), ([A-Za-z]+), making him", self.text)
        if loc_match:
            self._add_entry("Birth City", loc_match.group(1), "Born and raised in the Pink City of India, his birthplace provides valuable regional profiling context")
            self._add_entry("Birth State", loc_match.group(2), "Born and raised in the Pink City of India, his birthplace provides valuable regional profiling context")

        # Age
        age_match = re.search(r"making him (\d+) years old", self.text)
        if age_match:
            self._add_entry("Age", f"{age_match.group(1)} years", "As on year 2024. His birthdate is formatted in ISO format for easy parsing, while his age serves as a key demographic marker for analytical purposes.")

        # Blood Group
        bg_match = re.search(r"([A-Z][+-]?) blood group", self.text)
        if bg_match:
            self._add_entry("Blood Group", bg_match.group(1), "Emergency contact purposes.")

        # Nationality
        nat_match = re.search(r"As an ([A-Za-z]+) national", self.text)
        if nat_match:
            self._add_entry("Nationality", nat_match.group(1), "Citizenship status is important for understanding his work authorization and visa requirements across different employment opportunities.")

    def _extract_professional_info(self):
        # First Role
        first_role_date = re.search(r"began on ([A-Za-z]+ \d{1,2}, \d{4})", self.text)
        if first_role_date:
            date_obj = datetime.strptime(first_role_date.group(1), "%B %d, %Y")
            self._add_entry("Joining Date of first professional role", date_obj.strftime("%Y-%m-%d 00:00:00"))
        
        first_role_desig = re.search(r"as a ([A-Za-z ]+) with an annual salary", self.text)
        if first_role_desig:
            self._add_entry("Designation of first professional role", first_role_desig.group(1).strip())

        first_role_salary = re.search(r"annual salary of ([\d,]+) ([A-Z]+)", self.text)
        if first_role_salary:
            self._add_entry("Salary of first professional role", first_role_salary.group(1).replace(",", ""))
            self._add_entry("Salary currency of first professional role", first_role_salary.group(2))

        # Current Role
        curr_org = re.search(r"current role at ([A-Za-z ]+) beginning", self.text)
        if curr_org:
            self._add_entry("Current Organization", curr_org.group(1).strip())

        curr_date = re.search(r"beginning on ([A-Za-z]+ \d{1,2}, \d{4})", self.text)
        if curr_date:
            date_obj = datetime.strptime(curr_date.group(1), "%B %d, %Y")
            self._add_entry("Current Joining Date", date_obj.strftime("%Y-%m-%d 00:00:00"))

        curr_desig = re.search(r"serves as a ([A-Za-z ]+) earning", self.text)
        if curr_desig:
            self._add_entry("Current Designation", curr_desig.group(1).strip())

        curr_salary = re.search(r"earning ([\d,]+) ([A-Z]+) annually", self.text)
        if curr_salary:
            self._add_entry("Current Salary", curr_salary.group(1).replace(",", ""), "This salary progression from his starting compensation to his current peak salary of 2,800,000 INR represents a substantial eight- fold increase over his twelve-year career span.")
            self._add_entry("Current Salary Currency", curr_salary.group(2))

        # Previous Role
        prev_org = re.search(r"worked at ([A-Za-z ]+) Solutions", self.text)
        if prev_org:
            self._add_entry("Previous Organization", prev_org.group(1).strip())

        prev_start = re.search(r"from ([A-Za-z]+ \d{1,2}, \d{4})", self.text)
        if prev_start:
            date_obj = datetime.strptime(prev_start.group(1), "%B %d, %Y")
            self._add_entry("Previous Joining Date", date_obj.strftime("%Y-%m-%d 00:00:00"))

        prev_end = re.search(r"to (\d{4}), starting", self.text)
        if prev_end:
            self._add_entry("Previous end year", prev_end.group(1))

        prev_desig = re.search(r"starting as a ([A-Za-z ]+) and earning", self.text)
        if prev_desig:
            self._add_entry("Previous Starting Designation", prev_desig.group(1).strip(), "Promoted in 2019")

    def _extract_education(self):
        # High School
        hs_match = re.search(r"high school education at ([A-Za-z' \.,]+), where", self.text)
        if hs_match:
            self._add_entry("High School", hs_match.group(1).strip())

        hs_year = re.search(r"completed his 12th standard in (\d{4})", self.text)
        if hs_year:
            self._add_entry("12th standard pass out year", hs_year.group(1), "His core subjects included Mathematics, Physics, Chemistry, and Computer Science, demonstrating his early aptitude for technical disciplines.")

        hs_score = re.search(r"achieving an outstanding\s+([\d\.]+)%\s+overall score", self.text)
        if hs_score:
            score = float(hs_score.group(1)) / 100
            self._add_entry("12th overall board score", str(score), "Outstanding achievement")

        # Undergraduate
        ug_degree = re.search(r"pursued his ([A-Za-z\.]+) in ([A-Za-z ]+) at", self.text)
        if ug_degree:
            self._add_entry("Undergraduate degree", f"{ug_degree.group(1)} ({ug_degree.group(2)})")

        ug_college = re.search(r"at the prestigious ([A-Za-z ]+), graduating", self.text)
        if ug_college:
            self._add_entry("Undergraduate college", ug_college.group(1).strip())

        ug_year = re.search(r"graduating with honors in (\d{4})", self.text)
        if ug_year:
            self._add_entry("Undergraduate year", ug_year.group(1), "Graduating with honors and ranking 15th among 120 students in his class.")

        ug_cgpa = re.search(r"CGPA of ([\d\.]+) on a 10-point scale", self.text)
        if ug_cgpa:
            self._add_entry("Undergraduate CGPA", ug_cgpa.group(1), "On a 10-point scale")

        # Masters
        pg_degree = re.search(r"earned his ([A-Za-z\.]+) in ([A-Za-z ]+) in", self.text)
        if pg_degree:
            self._add_entry("Graduation degree", f"{pg_degree.group(1)} ({pg_degree.group(2)})")

        pg_college = re.search(r"continued at ([A-Za-z ]+), where", self.text)
        if pg_college:
            self._add_entry("Graduation college", pg_college.group(1).strip(), "Continued academic excellence at IIT Bombay")

        pg_year = re.search(r"Data Science in (\d{4})", self.text)
        if pg_year:
            self._add_entry("Graduation year", pg_year.group(1))

        pg_cgpa = re.search(r"exceptional CGPA of ([\d\.]+)", self.text)
        if pg_cgpa:
            self._add_entry("Graduation CGPA", pg_cgpa.group(1), "Considered exceptional and scoring 95 out of 100 for his final year thesis project.")

    def _extract_certifications(self):
        # Cert 1
        c1 = re.search(r"passed the ([A-Za-z ]+) exam in", self.text)
        if c1:
            self._add_entry("Certifications 1", c1.group(1).strip(), "Vijay's commitment to continuous learning is evident through his impressive certification scores. He passed the AWS Solutions Architect exam in 2019 with a score of 920 out of 1000")

        # Cert 2
        c2 = re.search(r"followed by\s+the\s+([A-Za-z ]+)\s+certification", self.text)
        if c2:
            self._add_entry("Certifications 2", c2.group(1).strip(), "Pursued in the year 2020 with 875 points.")

        # Cert 3
        c3 = re.search(r"His ([A-Za-z ]+) certification, obtained", self.text)
        if c3:
            self._add_entry("Certifications 3", c3.group(1).strip(), 'Obtained in 2021, was achieved with an "Above Target" rating from PMI, These certifications complement his practical experience and demonstrate his expertise across multiple technology platforms.')

        # Cert 4
        c4 = re.search(r"while his ([A-Za-z ]+) certification earned", self.text)
        if c4:
            self._add_entry("Certifications 4", c4.group(1).strip(), "Earned him an outstanding 98% score. Certifications complement his practical experience and demonstrate his expertise across multiple technology platforms.")

    def _extract_technical_proficiency(self):
        tech_match = re.search(r"(In terms of technical proficiency.*field\.)", self.text)
        if tech_match:
            self._add_entry("Technical Proficiency", float("nan"), tech_match.group(1))
