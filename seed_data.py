from neo4j import GraphDatabase
from dotenv import load_dotenv
import os

load_dotenv()

URI      = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))

def seed(tx):
    tx.run("MATCH (n) DETACH DELETE n")  # clear existing data

    tx.run("""
    // Publishers
    MERGE (dc:Publisher {name: 'DC Ink', country: 'USA'})
    MERGE (vm:Publisher {name: 'Vertigo', country: 'USA'})
    MERGE (cc:Publisher {name: 'ComixCanal Press', country: 'India'})

    // Genres
    MERGE (sup:Genre {name: 'Superhero'})
    MERGE (hor:Genre {name: 'Horror'})
    MERGE (mys:Genre {name: 'Mystery'})
    MERGE (fnt:Genre {name: 'Fantasy'})
    MERGE (slc:Genre {name: 'Slice of Life'})

    // Authors
    MERGE (alan:Author {name: 'Alan Moore', nationality: 'British', birth_year: 1953})
    MERGE (neil:Author {name: 'Neil Gaiman', nationality: 'British', birth_year: 1960})
    MERGE (priya:Author {name: 'Priya Rao', nationality: 'Indian', birth_year: 1988})
    MERGE (ravi:Author {name: 'Ravi Menon', nationality: 'Indian', birth_year: 1991})
    MERGE (sara:Author {name: 'Sara Okafor', nationality: 'Nigerian', birth_year: 1985})

    // Comics
    MERGE (wm:Comic {title: 'Watchmen', year: 1986, issue_count: 12, rating: 9.8})
    MERGE (vv:Comic {title: 'V for Vendetta', year: 1988, issue_count: 10, rating: 9.5})
    MERGE (sp:Comic {title: 'Sandman', year: 1989, issue_count: 75, rating: 9.7})
    MERGE (am:Comic {title: 'American Gods', year: 2017, issue_count: 9, rating: 8.9})
    MERGE (mk:Comic {title: 'Mumbai Knights', year: 2021, issue_count: 6, rating: 8.2})
    MERGE (ds:Comic {title: 'Dusk Serpent', year: 2022, issue_count: 4, rating: 7.9})
    MERGE (cr:Comic {title: 'Chennai Rains', year: 2023, issue_count: 3, rating: 8.5})
    MERGE (lg:Comic {title: 'Lagos Ghost', year: 2020, issue_count: 5, rating: 8.7})
    MERGE (ss:Comic {title: 'Shadow Sutra', year: 2022, issue_count: 8, rating: 8.1})

    // WROTE relationships
    MERGE (alan)-[:WROTE]->(wm)
    MERGE (alan)-[:WROTE]->(vv)
    MERGE (neil)-[:WROTE]->(sp)
    MERGE (neil)-[:WROTE]->(am)
    MERGE (priya)-[:WROTE]->(mk)
    MERGE (priya)-[:WROTE]->(cr)
    MERGE (ravi)-[:WROTE]->(ds)
    MERGE (ravi)-[:WROTE]->(ss)
    MERGE (sara)-[:WROTE]->(lg)

    // BELONGS_TO relationships
    MERGE (wm)-[:BELONGS_TO]->(sup)
    MERGE (vv)-[:BELONGS_TO]->(mys)
    MERGE (sp)-[:BELONGS_TO]->(fnt)
    MERGE (am)-[:BELONGS_TO]->(fnt)
    MERGE (mk)-[:BELONGS_TO]->(sup)
    MERGE (ds)-[:BELONGS_TO]->(hor)
    MERGE (cr)-[:BELONGS_TO]->(slc)
    MERGE (lg)-[:BELONGS_TO]->(hor)
    MERGE (ss)-[:BELONGS_TO]->(mys)

    // PUBLISHED_BY relationships
    MERGE (wm)-[:PUBLISHED_BY]->(dc)
    MERGE (vv)-[:PUBLISHED_BY]->(dc)
    MERGE (sp)-[:PUBLISHED_BY]->(vm)
    MERGE (am)-[:PUBLISHED_BY]->(vm)
    MERGE (mk)-[:PUBLISHED_BY]->(cc)
    MERGE (ds)-[:PUBLISHED_BY]->(cc)
    MERGE (cr)-[:PUBLISHED_BY]->(cc)
    MERGE (lg)-[:PUBLISHED_BY]->(cc)
    MERGE (ss)-[:PUBLISHED_BY]->(cc)

    // WORKS_FOR relationships
    MERGE (alan)-[:WORKS_FOR]->(dc)
    MERGE (neil)-[:WORKS_FOR]->(vm)
    MERGE (priya)-[:WORKS_FOR]->(cc)
    MERGE (ravi)-[:WORKS_FOR]->(cc)
    MERGE (sara)-[:WORKS_FOR]->(cc)
    """)

# change this line at the bottom
with driver.session(database=os.getenv("NEO4J_DATABASE")) as session:
    session.execute_write(seed)
    print("ComixCanal graph seeded successfully!")

driver.close()