"""
Local Image Proxy Simulator

Simulates local caching of container images in an
air-gapped or intermittently connected environment.
"""

local_cache = {}


def get_image(image_name):
    """Return an image from cache or simulate downloading it."""

    if image_name in local_cache:
        print(f"[CACHE HIT] {image_name} is already cached.")
        return local_cache[image_name]

    print(f"[CACHE MISS] {image_name} is not in the local cache.")
    print(f"[DOWNLOAD] Fetching {image_name} from the upstream source...")

    image_data = f"Simulated image data for {image_name}"

    local_cache[image_name] = image_data

    print(f"[CACHED] {image_name} is now available locally.")

    return image_data


def main():
    """Demonstrate repeated image requests."""

    images = [
        "nginx:latest",
        "redis:latest",
        "nginx:latest",
        "redis:latest",
    ]

    for image in images:
        print(f"\nRequesting: {image}")
        get_image(image)


if __name__ == "__main__":
    main()
