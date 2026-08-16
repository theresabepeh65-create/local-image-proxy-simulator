"""
Local Image Proxy Simulator

A simple simulation of how local caching can reduce
repeated downloads of container images.
"""

local_cache = {}


def get_image(image_name):
    """Check the local cache before downloading an image."""

    if image_name in local_cache:
        print(f"[CACHE HIT] {image_name} is already available locally.")
        return local_cache[image_name]

    print(f"[CACHE MISS] {image_name} is not available locally.")
    print(f"[DOWNLOAD] Fetching {image_name} from remote source...")

    image_data = f"Simulated image data for {image_name}"
    local_cache[image_name] = image_data

    print(f"[CACHED] {image_name} is now available locally.")

    return image_data


def main():
    images = [
        "nginx:latest",
        "python:3.12",
        "nginx:latest"
    ]

    for image in images:
        get_image(image)
        print()


if __name__ == "__main__":
    main()
