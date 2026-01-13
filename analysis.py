from sklearn.feature_extraction.text import TfidfVectorizer

def extract_keywords (clean_text, top_n):
    vectorizer = TfidfVectorizer(stop_words="english") #metni sayıya çevirmek için
    tfidf_matrix = vectorizer.fit_transform([clean_text])
    
    scores = tfidf_matrix.toarray()[0] #kelimenin önemi
    words = vectorizer.get_feature_names_out()
    
    word_scores = list(zip(words, scores))
    sorted_words = sorted (word_scores, key=lambda x: x[1], reverse = True) #sıralama
    
    return sorted_words[:top_n]