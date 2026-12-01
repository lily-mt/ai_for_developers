# import os
# from dotenv import load_dotenv
# from openai import OpenAI

# load_dotenv(override=True)
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

#1
# class Day(BaseModel):
#     day: int
#     activities: list[str]


# class TravelPlan(BaseModel):
#     city: str
#     days: list[Day]

# city=input("შეიყვანეთ ქალაქი: ").strip()
# day=int(input("შეიყვანეთ დღეების რაოდენობა: ").strip())

# response = client.responses.parse(
#     model="gpt-5-nano",
#     instructions=(
#         "შენ ხარ მოგზაურობის დამგეგმავი. შეადგინე მითითებული ქალაქისა და დღეების რაოდენობის მიხედვით რეალისტური, საინტერესო დღიური აქტივობების გეგმა."
#     ),
#     input=f"ქალაქი: {city}, დღეების რაოდენობა: {day}",
#     text_format=TravelPlan,
# )
# plan = response.output_parsed

# print(f"მოგზაურობის გეგმა — {plan.city}")
# for d in plan.days:
#     print(f"დღე {d.day}:")
#     for activity in d.activities:
#         print(f"  - {activity}")
#     print()




#2

# class Mistake(BaseModel):
#     original: str
#     correction: str
#     explanation: str

# class GrammatResponse(BaseModel):
#     is_correct: bool
#     mistakes: list[Mistake]
#     correct_sentence: str




# grammat_response = response.output_parsed

# while True:
#     sentence = input("შეიყვანეთ წინადადება: ").strip()

#     if sentence == "exit":
#         print("პროგრამა დასრულდა.")
#         break

#     response = client.responses.parse(
#         model="gpt-5-nano",
#         instructions=(
#             "შენ ხარ ბოტი რომელიც შეამოწმებს შემოსულ წინადადებას, შეამოწმებს არის თუ არა სწორი, თუ არა მაშინ გაასწორებს შეცდომებს, განმარტავს მას ქართულად და დააბრუნებს სწორ წინადადებას."
#         ),
#         input=sentence,
#         text_format=GrammatResponse,
#     )

#     grammat_response = response.output_parsed

#     if grammat_response.is_correct:
#         print("წინადადება სწორია!")
#     else:
#         print("წინადადება არასწორია.")
#         print(f"შესწორებული წინადადება: {grammat_response.correct_sentence}")
#         for m in grammat_response.mistakes:
#             print(f"შეცდომა: {m.original} -> {m.correction}")
#             print(f"განმარტება: {m.explanation}")



