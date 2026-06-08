import streamlit as st

if "cart" not in st.session_state:
    st.session_state.cart = []

st.title("The Zone of Order")
st.header("Build Your Cart")

# Prices
PRICES = {
    "OG": 8,
    "Baconater": 10,
    "Cheez": 7,
    "Green Machine": 9,
    "Minerz": 11,
    "Thicc boy": 12,
    "Double Trouble, Double Thicc": 14,
    "patty": 2,
    "topping": 1
}

# ---------------- SESSION STATE ----------------
if "last_removed" not in st.session_state:
    st.session_state.last_removed = None

if "last_removed_index" not in st.session_state:
    st.session_state.last_removed_index = None

# ---------------- BURGER BUILDER ----------------
def burger_builder():
    complete = st.selectbox(
        "Complete Burger (or None)",
        ["None", "OG", "Baconater", "Cheez", "Green Machine", "Minerz", "Thicc boy", "Double Trouble, Double Thicc"]
    )

    patties = st.selectbox("Patties", [0, 1, 2, 3])
    top = st.selectbox("Top", ["None", "Cheese", "Lettuce", "Pickles", "Tomatoes", "Bacon"])
    middle = st.selectbox("Middle", ["None", "Cheese", "Lettuce", "Pickles", "Tomatoes", "Bacon"])
    bottom = st.selectbox("Bottom", ["None", "Cheese", "Lettuce", "Pickles", "Tomatoes", "Bacon"])

    return {
        "complete": complete,
        "patties": patties,
        "top": top,
        "middle": middle,
        "bottom": bottom
    }

# ---------------- ADD TO CART ----------------
st.subheader("🍔 Create a Burger")

burger = burger_builder()

if st.button("Add to Cart 🛒"):
    st.session_state.cart.append(burger)
    st.success("Added to cart!")

# ---------------- CART DISPLAY ----------------
st.subheader("🛒 Your Cart")

total_cost = 0

for i, item in enumerate(st.session_state.cart):
    st.markdown(f"### Burger {i + 1}")

    cost = 0

    if item["complete"] != "None":
        st.write(f"🍔 Complete: {item['complete']}")
        cost = PRICES[item["complete"]]
    else:
        st.write(f"Patties: {item["patties"]}")
        cost += item["patties"] * PRICES["patty"]

        if item["top"] != "None":
            st.write(f"Top: {item["top"]}")
            cost += PRICES["topping"]

        if item["middle"] != "None":
            st.write(f"Middle: {item["middle"]}")
            cost += PRICES["topping"]

        if item["bottom"] != "None":
            st.write(f"Bottom: {item["bottom"]}")
            cost += PRICES["topping"]

    st.write(f"💵 Item Price: ${cost}")
    total_cost += cost

    # ---------------- REMOVE BUTTON ----------------
    if st.button(f"🗑️ Remove Burger {i + 1}", key=f"remove_{i}"):
        st.session_state.last_removed = item
        st.session_state.last_removed_index = i
        st.session_state.cart.pop(i)
        st.rerun()

# ---------------- UNDO SECTION ----------------
st.subheader("↩️ Undo Last Action")

if st.session_state.last_removed is not None:
    if st.button("Undo Remove"):
        idx = st.session_state.last_removed_index
        st.session_state.cart.insert(idx, st.session_state.last_removed)

        st.session_state.last_removed = None
        st.session_state.last_removed_index = None

        st.success("Restored last removed burger!")
        st.rerun()

# ---------------- CHECKOUT ----------------
st.subheader("🧾 Checkout")

st.write(f"Total Items: {len(st.session_state.cart)}")
st.success(f"Total Cost: ${total_cost}")

if st.button("Checkout 🧾"):
    st.session_state.cart.clear()
    st.session_state.last_removed = None
    st.session_state.last_removed_index = None

    st.success("Order placed! Cart cleared 🍔")
    st.rerun()