# Exercise 2.5: scaling

The scaling exercise app is in this folder, copied from
docker-hy/material-applications. It has three parts: a calculator page on
port 3000, a compute service that takes 3 to 4 seconds per calculation, and
a load balancer on port 80 that spreads the work over the compute
containers.

The test on the calculator page sends 10 calculations at once and gives
them 30 seconds. With one compute container the 10 calculations took
35.2 seconds, so the button stayed orange. After scaling to 4 compute
containers the same 10 finished in 17.8 seconds, inside the limit, and
the button turned green.

Commands used:

```console
docker compose up -d
docker compose up -d --scale compute=4
docker compose down
```

To check the timings by hand, send 10 parallel requests to the load
balancer and time them:

```console
for i in $(seq 1 10); do curl -s -o /dev/null -w "%{http_code} " -X POST \
  -H "Content-Type: application/json" -H "Host: compute.localtest.me" \
  -d "{\"val1\":$i,\"val2\":$i,\"operation\":\"+\"}" http://localhost:80/ & done; wait; echo
```
