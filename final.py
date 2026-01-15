# 1. importing extention
import streamlit as st
import google.generativeai as ai

# 2. app title
st.title('studying AI assisstnt')

# 3. creating 2 columns 
col1, col2 = st.columns(2)

with col1:
    subjects = ['math', 'english', 'arabic', 'ict', 
                'science', 'islamic religion', 'french']
    
    subject = st.selectbox('choos subject:', subjects)

    tones = ['professional', 'friendly', 'happy', 'simplified']
    tone = st.selectbox('choose tone:', tones)

    with col2:
        details = ['brief', 'medium', 'detailed']
        detail = st.selectbox('choose details level:', details)

        edu_levels = ['elementer', 'junior', 'senior']
        edu_level = st.selectbox('choose educational level:', edu_levels)
st.divider()


# 4. taking user question
question = st.text_area('enter your question:')

if st.button('get answer'):
    model_name = 'gemini-3-flash-preview'



# 1. accessing gemini
ai.configure(api_key = 'AIzaSyBlLMC3HJo9B2aVC-c0ih3A4ybH0YgvQjQ')

# 2. choosing the model
model = ai.GenerativeModel(model_name = 'gemini-3-flash-preview')

# 3. giving the request
prompt =  f'''
iam a student in {edu_level} stage and iam studying
{subject}. so, i need you to help me with the question:
{question} with a {tone} tone and {details} level of
details.
'''

# 4. taking the answer
with st.spinner('generating....'):
    response = model.generate_content(prompt)
st.write(response.text)
