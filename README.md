# Helpful commands
```
docker build -t my_library_dev .
docker run -it --name my_library_dev_container -v $(pwd)/src:/workspace/src my_library_dev

docker-compose build
docker-compose up -d
docker exec -it test bash



```

## Error Messages
```
DEPRECATED: The legacy builder is deprecated and will be removed in a future release.
            Install the buildx component to build images with BuildKit:
            https://docs.docker.com/go/buildx/

permission denied while trying to connect to the Docker daemon socket at unix:///var/run/docker.sock: Post "http://%2Fvar%2Frun%2Fdocker.sock/v1.24/build?buildargs=%7B%7D&cachefrom=%5B%5D&cgroupparent=&cpuperiod=0&cpuquota=0&cpusetcpus=&cpusetmems=&cpushares=0&dockerfile=Dockerfile&labels=%7B%7D&memory=0&memswap=0&networkmode=default&rm=1&shmsize=0&t=test_pg&target=&ulimits=null&version=1": dial unix /var/run/docker.sock: connect: permission denied
```
