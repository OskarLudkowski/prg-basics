
original_file = 'healthy_lifestyle.txt'
target_file = 'copy_healthy_lifestyle.txt'


with open(original_file, 'r') as infile:
    content = infile.read()


with open(target_file, 'w') as outfile:
    outfile.write(content)
