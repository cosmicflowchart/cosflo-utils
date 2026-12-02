import marimo

__generated_with = "0.14.10"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    from datetime import datetime
    return (datetime,)


@app.cell
def _():
    from generators import generate_price_tags
    return (generate_price_tags,)


@app.cell
def _():
    products = [
        {
            "sku": "AM0101",
            "title": "Mimic Chest",
            "subtitle": "Amigurumi",
            "price": 250,
            "quantity": 10,
        },
        {
            "sku": "AM0102",
            "title": "Rocky (book)",
            "subtitle": "Amigurumi",
            "price": 250,
            "quantity": 10,
        },
        {
            "sku": "AM0103",
            "title": "Rocky (movie)",
            "subtitle": "Amigurumi",
            "price": 250,
            "quantity": 10,
        },
        {
            "sku": "KC0001",
            "title": "Alien",
            "subtitle": "Keychain",
            "price": 100,
            "quantity": 5,
        },
        {
            "sku": "KC0002",
            "title": "Cthulhu",
            "subtitle": "Keychain",
            "price": 100,
            "quantity": 5,
        },
        {
            "sku": "KC0003",
            "title": "Axolotl",
            "subtitle": "Keychain",
            "price": 100,
            "quantity": 5,
        },
        {
            "sku": "KC0004",
            "title": "Mindflayer",
            "subtitle": "Keychain",
            "price": 100,
            "quantity": 5,
        },
        {
            "sku": "KC0005",
            "title": "Beholder",
            "subtitle": "Keychain",
            "price": 100,
            "quantity": 10,
        },
    ]
    return (products,)


@app.cell
def _(products):
    print(sum([p["quantity"] for p in products]))
    return


@app.cell
def _(datetime, generate_price_tags, products):
    now = datetime.now()
    generate_price_tags(f"price-tags-{now:%Y-%m-%d}.pdf", products)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
