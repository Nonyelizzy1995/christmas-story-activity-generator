CITIES={"London":("Big Ben is a bell","mince pies"),"Paris":("hello is bonjour","panettone is Italian, croissants are French"),"Lagos":("Lekki canopy walkway","jollof rice"),"Rome":("panettone","La Befana")}
def activity(city):
    if city not in CITIES: raise ValueError(f"Choose one of: {', '.join(CITIES)}")
    fact,food=CITIES[city]
    return f"# Christmas in {city}\n\nLearn: {fact}.\nTaste or draw: {food}.\nKindness mission: make a card for someone today.\nDraw: you and a new friend in {city}.\n"
if __name__=="__main__":
    import sys; print(activity(sys.argv[1] if len(sys.argv)>1 else "London"))
