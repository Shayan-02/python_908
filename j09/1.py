emp = {
    "emp1" : {
        "name" : {
            "fname" : "ali",
            "lname" : "rezaee"
        },
        "age" : 30,
        "sallery" : "5000$",
        "job" : {
            "primary": "accountant",
            "secondry": "snapp"
        }
    },
    "emp2" : {
            "name" : {
                "fname" : "reza",
                "lname" : "akbari"
            },
            "age" : 35,
            "sallery" : "6000$",
            "job" : "IT manager",
        },
}

print(emp["emp1"]["name"]["lname"])