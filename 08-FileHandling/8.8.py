
employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'


job_title = 'Software Engineer'

with open(employees_file, 'r') as infile:
    with open(position_file, 'w') as outfile:
        for line in infile:
            if job_title in line:
                outfile.write(line)
