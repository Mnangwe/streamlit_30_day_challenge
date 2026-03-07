import streamlit as st

st.title('st.form')

st.header('1. Example of using `with` notation')
st.subheader('Coffee machine')

with st.form('new_form'):
    st.subheader('**Order your coffee**')

    coffee_bean = st.selectbox('Coffee bean', ['Arabica', 'Robusta'])
    coffee_roast = st.selectbox('Coffee roast', ['Light', 'Medium', 'Dark'])
    brewing = st.selectbox('Brewing method', ['Aeropress', 'Drip', 'French press', 'Moka pot', 'Siphon'])
    serving_type = st.selectbox("Serving format", ["Hot", "Iced", "Frappe"])
    milk = st.select_slider('Milk intensity', ['None', 'Low', 'Medium', 'High'])
    owncup = st.checkbox('Bring own up')

    submitted = st.form_submit_button('Submit')

    if submitted:
        st.markdown(
            f"""
            ☕ You have ordered:
            - Coffee bean: `{coffee_bean}`
            - Coffee roast: `{coffee_roast}`
            - Brewing: `{brewing}`
            - Serving type: `{serving_type}`
            - Milk: `{milk}`
            - Bring own cup: `{owncup}`
        """
        )
    else:
        st.write("☝️ Place your order!")


st.header('2. Example of object notation')

form = st.form('form_2')
selected = form.slider('Select a value')
form.form_submit_button('Submit')

st.write('Selected value: ', selected)