# Setup

```sh
cp values.secret.example.yaml values.secret.yaml
```

# Running

```sh
helm upgrade bkyz bkyz -f bkyz/values.secret.yaml
```

# Development

```sh
helm template bkyz bkyz -f bkyz/values.secret.yaml
```