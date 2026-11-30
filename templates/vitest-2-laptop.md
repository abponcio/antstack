## Local Vitest 2 verification

On this laptop, use the Node version in the repository's `.nvmrc`. Run the unit tests with the following command:

```sh
NODE_OPTIONS=--max-old-space-size=1536 yarn test:unit:ci --no-file-parallelism --minWorkers=1 --maxWorkers=1
```

Append a test file path for a focused check. The `test:unit:ci` script runs Vitest once. Monitor the whole process tree under the laptop resource limits.
