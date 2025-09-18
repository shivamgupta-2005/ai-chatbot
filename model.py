from transformers import pipeline

chatbot = pipeline("question-answering", model="distilbert-base-uncased-distilled-squad")

def get_response(user_input):
    context = """The World Wide Web (WWW) is a system of interlinked hypertext documents 
    and resources accessed via the Internet. Users can view web pages using browsers."""
    
    response = chatbot(question=user_input, context=context)
    return response["answer"]
