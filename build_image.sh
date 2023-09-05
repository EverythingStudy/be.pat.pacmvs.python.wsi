#!/bin/bash
REPOSITORIES='jenkins/st-image-python-dev'
PROJECTNAME='st-image-python-dev'
HARBOR_IP='192.168.52.112'

DOCKER_PASSWORD=shengtong
DOCKER_USERNAME=shengtong


echo $DOCKER_PASSWORD | docker login $HARBOR_IP -u $DOCKER_USERNAME --password-stdin

VERSION="1.0"
BETA=$(date +%s)
echo "current version: [$VERSION] [$BETA]"

docker build . -t $HARBOR_IP/${REPOSITORIES}:v$VERSION-$BETA
docker push $HARBOR_IP/${REPOSITORIES}:v$VERSION-$BETA
docker rmi $HARBOR_IP/${REPOSITORIES}:v$VERSION-$BETA
