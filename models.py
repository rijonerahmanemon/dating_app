class User:

    def __init__(self,user_id,name,age,gender,department,interests,location,bio):
        self.user_id = user_id
        self.name = name
        self.age = age
        self.gender = gender
        self.department = department
        self.interests = interests
        self.location = location
        self.bio = bio

    def __str__(self):
        return(    
            f"Your Profile :"
            f"👤 Profile: {self.name}\n"
            f"   Age: {self.age}\n"
            f"   Gender: {self.gender}\n"
            f"   Interests: {self.interests}\n"
            f"   Location: {self.location}\n"
            f"   Bio: {self.bio}\n"
        )   

    def __repr__(self):
        return ( 
                f"User(user_id={self.user_id}, "
                f"name='{self.name}', " 
                f"age={self.age}, " 
                f"gender='{self.gender}', " 
                f"department='{self.department}', " 
                f"interests={self.interests}, " 
                f"location='{self.location}', " 
                f"bio='{self.bio}'"
                )

class Profile:
    def __init__(self, user, bio, interests):
        self.user = user
        self.bio = bio
        self.interests = interests  
        