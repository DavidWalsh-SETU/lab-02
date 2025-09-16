with open('auth.log', 'r') as f:
    pattern = r"\d+\.\d+\.\d+\.\d+"
    ips = [] 
    for line in f:
        print(re.findall(pattern,line))
