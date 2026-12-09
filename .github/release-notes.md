The v3.6.0 release named an image that was never pushed: the build step ran on the tag before it
existed in the registry. v3.6.1 builds and pushes first, then releases.
