# Cost-Benefit Analysis for multiple projects
projects = ["Bridge", "Road", "Dam"]
cost = [500000, 300000, 800000]
benefit = [700000, 450000, 1000000]

for i in range(len(projects)):
    ratio = benefit[i] / cost[i]

    print("Project:", projects[i])
    print("Benefit-Cost Ratio =", round(ratio, 2))

    if ratio > 1:
        print("Project is Economically Feasible")
    else:
        print("Project is Not Feasible")

    print()
