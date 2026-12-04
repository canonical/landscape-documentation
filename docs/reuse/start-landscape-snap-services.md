Landscape's services are managed by snapd. Start and enable them with:

```bash
sudo snap start --enable landscape-server
```

Confirm that the services are running:

```bash
sudo snap services landscape-server
```

To inspect the logs of an individual service, such as the API server, run:

```bash
sudo snap logs -f landscape-server.api
```
