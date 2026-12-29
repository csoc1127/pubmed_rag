from xml.etree import ElementTree as ET

tree = ET.parse('data/pubmed25n0001.xml')
root = tree.getroot()

print(len(root))

article = root[0]
pmid = article.find('.//PMID').text
print(pmid)

title = article.find('.//ArticleTitle').text
print(title)
