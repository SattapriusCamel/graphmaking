import matplotlib.pyplot as plt

lightmusicmembers = ['Ritsu', 'Mio', 'Tsumugi', 'Yui']
marksonmidterms = [87,95,92,2]
marks_perc= []
for x in marksonmidterms:
    res = (x/50) * 100
    marks_perc.append(res)
print(marks_perc)

def marks_line_chart():
    plt.plot(lightmusicmembers, marksonmidterms)
    plt.title('Light Music Club Members Marks on Mid Terms Graph')
    plt.xlabel("Member's name")
    plt.ylabel("Member's mark")
    plt.show()
marks_line_chart()

def percentage_bar_chart():
    plt.bar(lightmusicmembers, marks_perc)
    plt.title("Member's Percentage graph")
    plt.xlabel("Member's name")
    plt.ylabel("Member's mark")
    plt.show()
percentage_bar_chart()



