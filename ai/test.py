from openai import OpenAI

client = OpenAI()

#01
# # First API request
# response = client.responses.create(
#     model="gpt-5-nano",
#     input="the sky was beautiful late at night.",
#     instructions="always return answer in georgian"

# )

# print(response.output_text)

#02
# name=input()
# response = client.responses.create(
#     model="gpt-5-nano",
#     input=name,
#     instructions="determine which category name belongs to:cloth, electronics or other. and return name and what it belongs "

# )

# print(response.output_text)

#03
# name=input()
# response = client.responses.create(
#     model="gpt-4o-mini",
#     input=name,
#     max_output_tokens=64,
#     instructions="Determine the situation from the input and respond with only five words "
        
# )

# print(response.output_text)

#04
# import base64
# from pathlib import Path



# # quality controls the render. size and output_format describe the requested file.
# image_response = client.images.generate(
#     model="gpt-image-2.6-flare",
#     prompt='A colorful postcard illustration of a fictional planet with two moons, no lettering.',
#     size="1024x1024",
#     quality="low",
#     output_format="png",
# )
# # The first image is a Base64 string. Decode it before writing the file.
# image_base64 = image_response.data[0].b64_json
# image_bytes = base64.b64decode(image_base64)
# Path('postcard.png').write_bytes(image_bytes)
# print("Saved", 'postcard.png')


#05
# while True:
#     name=input().strip().lower()
    
#     if not name:
#         continue
#     if name=="stop":
#         break


#     response = client.responses.create(
#         model="gpt-4o-mini",
#         input=name,
#         instructions="translate this english text into french "
        
#     )

#     print(response.output_text)



#06
# client = OpenAI()

# opening = client.responses.create(
#     model="gpt-6-luna",
#     input='Start a short story about a lighthouse keeper. Include one memorable object.',
#     store=True,
# )
# print("First:", opening.output_text)

# # A previous ID supplies context. Set fresh instructions for this turn.
# follow_up = client.responses.create(
#     model="gpt-6-luna",
#     previous_response_id=opening.id,
#     input='Write an ending that brings back the memorable object.',
#     instructions='Write the ending in two short sentences.',
# )
# print("Follow-up:", follow_up.output_text)



