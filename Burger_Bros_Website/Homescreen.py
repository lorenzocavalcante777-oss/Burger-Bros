import streamlit as st
tab1, tab2 = st.tabs(["Home", "Creator"])

with tab1:
    st.title("Burger Bros")
    st.subheader("Welcome to Burger Bros Website!")
    #st.subheader("With this you can order online!")

    st.text("This is beta!")

    st.subheader("If you want to order in front of us, here's our location: W****************1 ")

    st.text("Stay alert for promos and BOGOs!")

    #st.subheader("What are ya waiting for? ORDER UP ALREADY! :wink:")
with tab2:
    st.title("The Creator of this site.")
    st.header("Lorenzo, me, stop looking at my name!")
    st.text("I have a chow chow named Toffee, and inventor of burger bros.")
    st.text("This was made a LOOOONG time ago, just waiting to be released")
    st.text("I also am slow in the brain")