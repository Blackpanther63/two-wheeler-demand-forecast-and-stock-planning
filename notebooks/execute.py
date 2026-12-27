import nbformat as nb,sys
from nbclient import NotebookClient
from pathlib import Path
p=Path('notebooks')
book=nb.v4.new_notebook()
for name,title in [('clean','Do all 24 files agree with Excel and the published checks?'),('forecast','Which three-month forecast should dealers use, and how much does Diwali timing matter?')]:
    book.cells.extend([nb.v4.new_markdown_cell('## '+title),nb.v4.new_code_cell((p/f'{name}.py').read_text())])
book.cells.append(nb.v4.new_code_cell("from IPython.display import Image, display\ndisplay(Image(filename='images/demand.png'))"))
nb.write(book,p/'Planning.ipynb')
NotebookClient(book,timeout=180,kernel_name='python3').execute()
nb.write(book,p/'Planning.ipynb')
print(book.cells[3].outputs[0].text[:850])
