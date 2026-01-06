from flask import Flask, request, render_template
import psycopg2
from psycopg2 import OperationalError

app = Flask(__name__)

# Database connection setup
try:
    conn = psycopg2.connect(
        dbname="ECP1",
        user="postgres",
        password="Riyaz_2004",
        host="localhost",
        port="5432"
    )
except OperationalError as e:
    print(f"Error connecting to PostgreSQL: {e}")

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    has_results = False  # Variable to check if there are results
    if request.method == "POST":
        rank = int(request.form["rank"])
        caste = request.form["caste"]

        with conn.cursor() as cur:
            column_map = {
                'oc': 'oc_boys',
                'bc_a': 'bc_a_boys',
                'bc_b': 'bc_b_boys',
                'bc_c': 'bc_c_boys',
                'bc_d': 'bc_d_boys',
                'bc_e': 'bc_e_boys',
                'sc': 'sc_boys',
                'st': 'st_boys',
                'ews_gen_ou': 'ews_gen_ou',
                'ews_girls_ou': 'ews_girls_ou'
            }
            column_name = column_map[caste]

            query = f"""
            SELECT institute_name,branch_name, tuition_fee, {column_name}, website
            FROM colleges
            WHERE {column_name} BETWEEN %s AND %s AND {column_name} != 0
            ORDER BY ABS({column_name} - %s)
            LIMIT 20;
            """
            try:
                cur.execute(query, (rank, rank + 10000, rank))
                results = cur.fetchall()
                has_results = bool(results)  # Set to True if there are results
            except psycopg2.Error as e:
                print(f"Error executing SQL query: {e}")
    
    return render_template("index.html", results=results, has_results=has_results)

if __name__ == "__main__":
    app.run(debug=True)
