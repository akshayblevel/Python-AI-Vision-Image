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
    visual_features=[VisualFeatures.PEOPLE],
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
  "peopleResult": {
    "values": [
      {
        "boundingBox": {
          "x": 0,
          "y": 295,
          "w": 518,
          "h": 1266
        },
        "confidence": 0.9094204306602478
      },
      {
        "boundingBox": {
          "x": 382,
          "y": 422,
          "w": 467,
          "h": 919
        },
        "confidence": 0.8908622860908508
      },
      {
        "boundingBox": {
          "x": 975,
          "y": 569,
          "w": 983,
          "h": 2427
        },
        "confidence": 0.8774499893188477
      },
      {
        "boundingBox": {
          "x": 974,
          "y": 575,
          "w": 575,
          "h": 947
        },
        "confidence": 0.17458151280879974
      },
      {
        "boundingBox": {
          "x": 1338,
          "y": 603,
          "w": 139,
          "h": 482
        },
        "confidence": 0.033010710030794144
      },
      {
        "boundingBox": {
          "x": 2825,
          "y": 270,
          "w": 169,
          "h": 494
        },
        "confidence": 0.010104901157319546
      },
      {
        "boundingBox": {
          "x": 0,
          "y": 1001,
          "w": 81,
          "h": 631
        },
        "confidence": 0.008088567294180393
      },
      {
        "boundingBox": {
          "x": 2688,
          "y": 467,
          "w": 35,
          "h": 196
        },
        "confidence": 0.00642387242987752
      },
      {
        "boundingBox": {
          "x": 2683,
          "y": 467,
          "w": 47,
          "h": 369
        },
        "confidence": 0.005189880728721619
      },
      {
        "boundingBox": {
          "x": 1251,
          "y": 2103,
          "w": 709,
          "h": 894
        },
        "confidence": 0.004307236522436142
      },
      {
        "boundingBox": {
          "x": 844,
          "y": 665,
          "w": 42,
          "h": 94
        },
        "confidence": 0.0037471705581992865
      },
      {
        "boundingBox": {
          "x": 0,
          "y": 1331,
          "w": 61,
          "h": 322
        },
        "confidence": 0.0036908267065882683
      },
      {
        "boundingBox": {
          "x": 919,
          "y": 677,
          "w": 43,
          "h": 78
        },
        "confidence": 0.0022503661457449198
      },
      {
        "boundingBox": {
          "x": 224,
          "y": 394,
          "w": 1094,
          "h": 1010
        },
        "confidence": 0.0021937943529337645
      },
      {
        "boundingBox": {
          "x": 1154,
          "y": 1210,
          "w": 733,
          "h": 1179
        },
        "confidence": 0.0018897316185757518
      },
      {
        "boundingBox": {
          "x": 1190,
          "y": 358,
          "w": 100,
          "h": 126
        },
        "confidence": 0.0012352991616353393
      }
    ]
  }
}
'''