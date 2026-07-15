from PIL import Image
import torch

from .model_loader import load_blip


class CaptionGenerator:
    """
    Handles image caption generation using the BLIP model.
    """

    def __init__(self):
        self.processor, self.model = load_blip()

    def generate_caption(self, image: Image.Image) -> str:
        """
        Generates a caption from a PIL Image.
        """

        inputs = self.processor(
            images=image,
            return_tensors="pt"
        )

        with torch.no_grad():
            output = self.model.generate(
                **inputs,
                max_new_tokens=50
            )

        caption = self.processor.decode(
            output[0],
            skip_special_tokens=True
        )

        return caption