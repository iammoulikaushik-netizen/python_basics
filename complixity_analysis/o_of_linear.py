
def find_paper(papers, name):
    for paper in papers:
        if paper == name:
            return True

    return False


papers = ["Anita", "Babita", "Saloni", "Ruhi", "Daya", "Madhvi"]

search_name = "Anita"

result = find_paper(papers, search_name)

if result:
    print("paper found")
else:
    print("paper not found")



