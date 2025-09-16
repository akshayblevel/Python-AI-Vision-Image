# pip install azure-ai-vision-imageanalysis
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
import json

endpoint = "https://visionasp.cognitiveservices.azure.com/"
key = ""
image_url = "https://github.com/user-attachments/assets/68628fa0-b5d0-4b20-9869-a0de9c6c3175"

client = ImageAnalysisClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(key)
)

result = client.analyze_from_url( 
    image_url=image_url,
    visual_features=[VisualFeatures.TAGS],
    language="en",
    gender_neutral_caption=True
)

try:
    if hasattr(result, "as_dict"):
        result_dict = result.as_dict()
    else:
        result_dict = result
    
    print("Response JSON:")
    print(json.dumps(result_dict, indent=2))
    print("\n")
except Exception as exception:
    print(f"Exception: {str(exception)}")
    
'''
OUTPUT:
{
  "modelVersion": "2023-10-01",
  "metadata": {
    "width": 3024,
    "height": 4032
  },
  "tagsResult": {
    "values": [
      {
        "name": "text",
        "confidence": 0.9953758716583252
      },
      {
        "name": "clothing",
        "confidence": 0.989494800567627
      },
      {
        "name": "footwear",
        "confidence": 0.9873781800270081
      },
      {
        "name": "human face",
        "confidence": 0.871698260307312
      },
      {
        "name": "floor",
        "confidence": 0.8143160343170166
      },
      {
        "name": "indoor",
        "confidence": 0.8037972450256348
      },
      {
        "name": "person",
        "confidence": 0.771308422088623
      },
      {
        "name": "sign",
        "confidence": 0.6258842945098877
      },
      {
        "name": "ground",
        "confidence": 0.5991384387016296
      }
    ]
  }
}
'''