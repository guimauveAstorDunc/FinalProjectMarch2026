docker build --platform linux/amd64 -t plaratermproject .
docker tag plaratermproject caseycarta/plaratermproject
docker push caseycarta/plaratermproject