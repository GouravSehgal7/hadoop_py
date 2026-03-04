@REM docker run -it --name hadoop-master --network hadoop-net -v "D:\code folder\hadoop\hadoop_py:/workspace" -p 8042:8042 -p 8088:8088 -p 9000:9000 -p 9864:9864 -p 9870:9870 7fd468117e8f

docker run -it -d ^
  --name hadoop-master ^
  --network hadoop-net ^
  -v "D:\code folder\hadoop\hadoop_py:/workspace" ^
  -p 8042:8042 ^
  -p 8088:8088 ^
  -p 9000:9000 ^
  -p 9864:9864 ^
  -p 9870:9870 ^
  7fd468117e8f

docker network create hadoop-net

docker compose up -d