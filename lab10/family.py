
from person import Person
from html import escape

# Family members
odi = Person("Odelie Copele", born="1824", died="1873")
paul = Person("Paul Grambois", born="1806")
eugenie = Person("Eugénie Granbois", born="1838", died="1907", mom=odi, dad=paul)

celeste = Person("Céleste Lamelle", born="1814", died="1877")
joey_b = Person("Joey Baquié", born="1811", died="1882")
ferdinand = Person("Ferdinand Baquié", born="1837", died="1883", mom=celeste, dad=joey_b)

louise = Person("Louise Baquié", born="1868", died="1945", mom=eugenie, dad=ferdinand)

julie = Person("Julienne Montreuil", born="1796", died="1833")
agenor = Person("Agenor Ramos", born="1803", died="1846")
marie = Person("Marie Ramos", born="1826", died="1904", mom=julie, dad=agenor)

marge = Person("Marguerite Cadeneth", born="1804", died="1870")
giacamo = Person("Giacamo Martino", born="1806", died="1852")
jacques = Person("Jacques Martinez", born="1822", died="1891", mom=marge, dad=giacamo)

joseph = Person("Joseph Martinez", born="1864", died="1926", mom=marie, dad=jacques)
adele = Person("Adele Martinez", mom=marie, dad=jacques)

mildred = Person("Mildred Martinez", born="1911", died="1990", mom=louise, dad=joseph)

jeanne_c = Person("Jeanne Chauvin", born="1840", died="1866")
romain = Person("Romain Prévost", born="1832", died="1879")
jeanne_p = Person("Jeanne Prévost", born="1864", mom=jeanne_c, dad=romain)

louise_a = Person("Louise Aubin", born="1814", died="1909")
pierre = Person("Pierre Fontaine", born="1818", died="1886")
ernie = Person("Ernest Fontaine", born="1857", died="1919", mom=louise_a, dad=pierre)

suzanne = Person("Suzanne Fontaine", born="1894", died="1979", mom=jeanne_p, dad=ernie)

vittoria = Person("Vittoria Trusiano", born="1813", died="1880")
francesco = Person("Francesco Alioto", born="c1813", died="c1880")
maria = Person("Maria Alioto", born="1834", died=">1908", mom=vittoria, dad=francesco)

concetta = Person("Concetta Buccafusca", born="c1795", died="1843")
giuseppe = Person("Giuseppe Riggitano", born="c1786", died="1864")
santo = Person("Santo Riggitano", born="1824", died="c1898", mom=concetta, dad=giuseppe)

salvatore = Person("Salvatore Riggitano", born="1876", died="1960", mom=maria, dad=santo)

louis = Person("Louis Prevost", born="1920", died="1997", mom=suzanne, dad=salvatore)

leo = Person("Robert Prevost", born="1955", mom=mildred, dad=louis)


# List of all known family members
people = [
    odi, paul, eugenie, celeste, joey_b,
    ferdinand, louise, julie, agenor, marie,
    marge, giacamo, jacques, joseph, adele,
    mildred, jeanne_c, romain, jeanne_p,
    louise_a, pierre, ernie, suzanne,
    vittoria, francesco, maria, concetta,
    giuseppe, santo, salvatore, louis, leo
]


# Generate HTML for a graphical family tree
def tree_html(person):
    name = escape(person.name)
    lifespan = escape(person.life_span_text())

    result = f"<li><div class='person'>{name}<br>{lifespan}</div>"

    if person.mom or person.dad:
        result += "<ul>"

        if person.mom:
            result += tree_html(person.mom)

        if person.dad:
            result += tree_html(person.dad)

        result += "</ul>"

    result += "</li>"
    return result


def generate_family_tree(person):
    page = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Family Archives</title>
        <style>
            body {
                background: #f5f0e8;
                font-family: Arial, sans-serif;
                padding: 30px;
            }

            h1 {
                color: #405b45;
            }

            ul {
                list-style: none;
                padding-left: 30px;
            }

            li {
                border-left: 2px solid #829b85;
                padding: 8px 15px;
            }

            .person {
                background: white;
                border: 2px solid #829b85;
                border-radius: 8px;
                padding: 12px;
                display: inline-block;
                min-width: 180px;
            }
        </style>
    </head>
    <body>
        <h1>Family Tree</h1>
        <ul>
    """

    page += tree_html(person)
    page += "</ul></body></html>"

    with open("family_tree.html", "w", encoding="utf-8") as file:
        file.write(page)

    print("Family tree saved to family_tree.html")


if __name__ == "__main__":

    # Print a person
    print(marie)

    # Test siblings
    print("\nSibling tests:")
    print(adele.is_sibling_of(joseph))
    print(joseph.is_sibling_of(adele))
    print(salvatore.is_sibling_of(louise))

    # Test object identity
    print("\nObject identity tests:")

    p1 = Person("Adele Martinez",
                mom=Person("Marie Ramos"),
                dad=Person("Jacques Martinez"))

    p2 = Person("Joseph Martinez",
                mom=Person("Marie Ramos"),
                dad=Person("Jacques Martinez"))

    print(p1.is_sibling_of(p2))

    p3 = Person("Marie Ramos")
    p4 = Person("Jacques Martinez")

    p1 = Person("Adele Martinez", mom=p3, dad=p4)
    p2 = Person("Joseph Martinez", mom=p3, dad=p4)

    print(p1.is_sibling_of(p2))

    # Test family relationships
    print("\nRelationship tests:")
    print(marie.is_parent_of(joseph))
    print(joseph.is_child_of(marie))
    print(julie.is_grandparent_of(joseph))

    # Display grandparents
    print("\nLeo's grandparents:")
    for person in leo.grandparents():
        print(person.name)

    # Display siblings
    print("\nJoseph's siblings:")
    for person in joseph.siblings(people):
        print(person.name)

    # Test first cousins using a fictional example
    example_child = Person("Example Child", mom=adele)

    print("\nFirst cousin test:")
    print(mildred.is_first_cousin_of(example_child))

    # Display children
    print("\nMarie's children:")
    for person in marie.children(people):
        print(person.name)

    # Count known ancestors
    print("\nLeo's known ancestors:")
    print(len(leo.ancestors()))

    # Print the full family tree
    print("\nFamily tree:")
    leo.print_family_tree()

    # Generate graphical family tree
    generate_family_tree(leo)
