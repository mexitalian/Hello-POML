from bs4 import BeautifulSoup
from jinja2 import Template

def render_poml(path, variables):
    with open(path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    # collect <let> defaults
    defaults = {let['name']: let.text.strip() for let in soup.find_all('let')}
    merged = {**defaults, **variables}

    # take inner text of <task>
    task_text = soup.find('task').text.strip()

    return Template(task_text).render(**merged)
