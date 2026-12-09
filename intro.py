import streamlit as st
st.title("Welcome to the Streamlit App!")
st.header("Deploying web app using :blue[Streamlit Cloud]")


st.write("This is a simple web application built using Streamlit. You can use this app to showcase your data, visualizations, and interactive features.")

agree=st.checkbox("I agree to the terms and conditions")
if agree:
    st.write("Thank you for agreeing to the terms and conditions. You can now proceed to use the app.")


genre = st.radio(
    "What's your favorite movie genre",
    [":rainbow[Comedy]", "***Drama***", "Documentary :movie_camera:"],
    captions=[
        "Laugh out loud.",
        "Get the popcorn.",
        "Never stop learning.",
    ],
)

if genre == ":rainbow[Comedy]":
    st.write("You selected comedy.")
elif genre == "***Drama***":
    st.write("You love drama hahahaha.")
else:
    st.write("You didn't select comedy and drama.")

num1=st.number_input("Enter a number")
num2=st.number_input("Enter another number")
if st.button("Add"):
    result=num1+num2
    st.write(f"The sum of {num1} and {num2} is {result}.")