from flask import Flask, jsonify, send_from_directory
import json

app = Flask(__name__, static_folder='.')

# ─────────────────────────────────────────────
#  DATOS DE LOS 4 SUPERMERCADOS
# ─────────────────────────────────────────────
SUPERMARKETS = [
    {"id": "walmart",   "name": "Walmart",   "color": "#0071CE", "accent": "#FFC220", "logo": "🛒"},
    {"id": "chedraui",  "name": "Chedraui",  "color": "#E31837", "accent": "#FFD700", "logo": "🏪"},
    {"id": "soriana",   "name": "Soriana",   "color": "#00843D", "accent": "#FFA500", "logo": "🛍️"},
    {"id": "costco",    "name": "Costco",    "color": "#005DAA", "accent": "#E31837", "logo": "📦"},
]

PRODUCTS = [
    # Lácteos
    {"id": "leche_lala",       "name": "Leche Lala 1L",          "category": "Lácteos",    "unit": "1 L",    "img": "🥛"},
    {"id": "yogurt_danone",    "name": "Yogurt Danone 900g",      "category": "Lácteos",    "unit": "900 g",  "img": "🫙"},
    {"id": "queso_oaxaca",     "name": "Queso Oaxaca 400g",       "category": "Lácteos",    "unit": "400 g",  "img": "🧀"},
    {"id": "mantequilla",      "name": "Mantequilla Lyncott 90g", "category": "Lácteos",    "unit": "90 g",   "img": "🧈"},
    # Bebidas
    {"id": "coca_cola",        "name": "Coca-Cola 2L",            "category": "Bebidas",    "unit": "2 L",    "img": "🥤"},
    {"id": "agua_ciel",        "name": "Agua Ciel 1.5L",          "category": "Bebidas",    "unit": "1.5 L",  "img": "💧"},
    {"id": "jugos_del_valle",  "name": "Jugo Del Valle 1L",       "category": "Bebidas",    "unit": "1 L",    "img": "🍊"},
    {"id": "cafe_nescafe",     "name": "Nescafé Clásico 100g",    "category": "Bebidas",    "unit": "100 g",  "img": "☕"},
    # Abarrotes
    {"id": "arroz_morelos",    "name": "Arroz Morelos 1kg",       "category": "Abarrotes",  "unit": "1 kg",   "img": "🍚"},
    {"id": "frijol_negro",     "name": "Frijol Negro 1kg",        "category": "Abarrotes",  "unit": "1 kg",   "img": "🫘"},
    {"id": "aceite_100%",      "name": "Aceite 1-2-3 946ml",      "category": "Abarrotes",  "unit": "946 ml", "img": "🫙"},
    {"id": "sal_la_fina",      "name": "Sal La Fina 1kg",         "category": "Abarrotes",  "unit": "1 kg",   "img": "🧂"},
    # Carnes
    {"id": "pechuga_pollo",    "name": "Pechuga de Pollo 1kg",    "category": "Carnes",     "unit": "1 kg",   "img": "🍗"},
    {"id": "carne_molida",     "name": "Carne Molida 1kg",        "category": "Carnes",     "unit": "1 kg",   "img": "🥩"},
    {"id": "jamon_fud",        "name": "Jamón FUD 500g",          "category": "Carnes",     "unit": "500 g",  "img": "🥓"},
    {"id": "chorizo",          "name": "Chorizo El Mexicano 200g","category": "Carnes",     "unit": "200 g",  "img": "🌭"},
    # Frutas y Verduras
    {"id": "manzana",          "name": "Manzana Gala 1kg",        "category": "Frutas",     "unit": "1 kg",   "img": "🍎"},
    {"id": "platano",          "name": "Plátano Tabasco 1kg",     "category": "Frutas",     "unit": "1 kg",   "img": "🍌"},
    {"id": "tomate",           "name": "Tomate Saladet 1kg",      "category": "Frutas",     "unit": "1 kg",   "img": "🍅"},
    {"id": "cebolla",          "name": "Cebolla Blanca 1kg",      "category": "Frutas",     "unit": "1 kg",   "img": "🧅"},
    # Limpieza
    {"id": "detergente_ariel", "name": "Ariel 2kg",               "category": "Limpieza",   "unit": "2 kg",   "img": "🧺"},
    {"id": "suavitel",         "name": "Suavitel 1L",             "category": "Limpieza",   "unit": "1 L",    "img": "🫧"},
    {"id": "fabuloso",         "name": "Fabuloso 1L",             "category": "Limpieza",   "unit": "1 L",    "img": "🧹"},
    {"id": "ajax",             "name": "Ajax 1kg",                "category": "Limpieza",   "unit": "1 kg",   "img": "🧽"},
    # Higiene
    {"id": "papel_higienico",  "name": "Cottonelle 4 rollos",     "category": "Higiene",    "unit": "4 pzas", "img": "🧻"},
    {"id": "shampoo_pantene",  "name": "Shampoo Pantene 400ml",   "category": "Higiene",    "unit": "400 ml", "img": "🧴"},
    {"id": "pasta_colgate",    "name": "Colgate Triple 75ml",     "category": "Higiene",    "unit": "75 ml",  "img": "🦷"},
    {"id": "jabon_zote",       "name": "Jabón Zote 400g",         "category": "Higiene",    "unit": "400 g",  "img": "🫧"},
    # Snacks
    {"id": "sabritas",         "name": "Sabritas Adobadas 45g",   "category": "Snacks",     "unit": "45 g",   "img": "🥔"},
    {"id": "gansito",          "name": "Gansito Marinela 1pza",   "category": "Snacks",     "unit": "1 pza",  "img": "🍰"},
]

# Precios base por supermercado (variaciones realistas)
import random
random.seed(42)

def gen_price(base, variation=0.18):
    return round(base * (1 + random.uniform(-variation, variation)), 2)

BASE_PRICES = {
    "leche_lala":20.5,"yogurt_danone":32.0,"queso_oaxaca":65.0,"mantequilla":18.0,
    "coca_cola":28.0,"agua_ciel":12.0,"jugos_del_valle":22.0,"cafe_nescafe":48.0,
    "arroz_morelos":24.0,"frijol_negro":28.0,"aceite_100%":55.0,"sal_la_fina":14.0,
    "pechuga_pollo":90.0,"carne_molida":105.0,"jamon_fud":55.0,"chorizo":38.0,
    "manzana":38.0,"platano":22.0,"tomate":30.0,"cebolla":18.0,
    "detergente_ariel":120.0,"suavitel":35.0,"fabuloso":28.0,"ajax":32.0,
    "papel_higienico":42.0,"shampoo_pantene":72.0,"pasta_colgate":38.0,"jabon_zote":16.0,
    "sabritas":18.0,"gansito":12.0,
}

PRICES = {}
for sup in SUPERMARKETS:
    PRICES[sup["id"]] = {}
    for pid, base in BASE_PRICES.items():
        PRICES[sup["id"]][pid] = gen_price(base)

# Descuentos especiales por super (simulando ofertas reales)
PRICES["walmart"]["coca_cola"]    = round(BASE_PRICES["coca_cola"] * 0.85, 2)
PRICES["chedraui"]["leche_lala"]  = round(BASE_PRICES["leche_lala"] * 0.82, 2)
PRICES["soriana"]["arroz_morelos"]= round(BASE_PRICES["arroz_morelos"] * 0.80, 2)
PRICES["costco"]["detergente_ariel"] = round(BASE_PRICES["detergente_ariel"] * 0.75, 2)
PRICES["walmart"]["pechuga_pollo"]= round(BASE_PRICES["pechuga_pollo"] * 0.88, 2)
PRICES["chedraui"]["sabritas"]    = round(BASE_PRICES["sabritas"] * 0.78, 2)
PRICES["soriana"]["shampoo_pantene"] = round(BASE_PRICES["shampoo_pantene"] * 0.83, 2)
PRICES["costco"]["papel_higienico"]  = round(BASE_PRICES["papel_higienico"] * 0.72, 2)

# ─────────────────────────────────────────────
#  ENDPOINTS
# ─────────────────────────────────────────────

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/supermarkets')
def get_supermarkets():
    return jsonify(SUPERMARKETS)

@app.route('/api/products')
def get_products():
    return jsonify(PRODUCTS)

@app.route('/api/prices')
def get_prices():
    result = []
    for p in PRODUCTS:
        pid = p["id"]
        price_data = []
        for sup in SUPERMARKETS:
            price_data.append({
                "supermarket_id": sup["id"],
                "price": PRICES[sup["id"]][pid]
            })
        price_data.sort(key=lambda x: x["price"])
        result.append({
            "product_id": pid,
            "prices": price_data
        })
    return jsonify(result)

@app.route('/api/compare/<product_id>')
def compare_product(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return jsonify({"error": "Producto no encontrado"}), 404

    prices = []
    for sup in SUPERMARKETS:
        prices.append({
            "supermarket": sup,
            "price": PRICES[sup["id"]][product_id]
        })
    prices.sort(key=lambda x: x["price"])

    cheapest = prices[0]
    most_expensive = prices[-1]
    savings = round(most_expensive["price"] - cheapest["price"], 2)
    savings_pct = round((savings / most_expensive["price"]) * 100, 1)

    return jsonify({
        "product": product,
        "prices": prices,
        "cheapest": cheapest,
        "most_expensive": most_expensive,
        "savings": savings,
        "savings_pct": savings_pct
    })

@app.route('/api/best-deals')
def best_deals():
    """Retorna el mejor precio de cada producto y en qué super."""
    deals = []
    for p in PRODUCTS:
        pid = p["id"]
        best = min(SUPERMARKETS, key=lambda s: PRICES[s["id"]][pid])
        worst = max(SUPERMARKETS, key=lambda s: PRICES[s["id"]][pid])
        best_price = PRICES[best["id"]][pid]
        worst_price = PRICES[worst["id"]][pid]
        deals.append({
            "product": p,
            "best_supermarket": best,
            "best_price": best_price,
            "savings": round(worst_price - best_price, 2)
        })
    deals.sort(key=lambda x: x["savings"], reverse=True)
    return jsonify(deals[:10])

@app.route('/api/cart-compare', methods=['GET'])
def cart_compare():
    """Calcula el total de todos los productos en cada super."""
    totals = {}
    for sup in SUPERMARKETS:
        total = sum(PRICES[sup["id"]].values())
        totals[sup["id"]] = {
            "supermarket": sup,
            "total": round(total, 2)
        }
    sorted_totals = sorted(totals.values(), key=lambda x: x["total"])
    return jsonify(sorted_totals)

if __name__ == '__main__':
    app.run(debug=True, port=5050)
