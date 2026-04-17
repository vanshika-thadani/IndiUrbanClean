from torchvision import transforms

def get_transforms(strategy):
    base = [
        transforms.Resize((224, 224)),
        transforms.ToTensor()
    ]

    if strategy == "rotation":
        aug = [transforms.RandomRotation(30)]
    elif strategy == "crop":
        aug = [transforms.RandomResizedCrop(224)]
    elif strategy == "color":
        aug = [transforms.ColorJitter(brightness=0.5, contrast=0.5)]
    elif strategy == "cutout":
        aug = [transforms.RandomErasing(p=0.5)]
    else:
        aug = []

    return transforms.Compose(aug + base)