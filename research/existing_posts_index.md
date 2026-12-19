# Existing Hashnode Posts Index (`kanchannath.hashnode.dev`)

Keep this list updated so Gemini Research Agents never repeat topics you already published among your 36+ posts.

## Verified Existing Articles (from `Now_Myself/data/articles.json`)
1. `everything-i-d-normally-npm-install-building-a-reverse-proxy-from-node-s-standard-library` — Everything I'd Normally npm Install: Building a Reverse Proxy From Node's Standard Library
2. `express-js-api-server-architecture-tutorial` — Express.js API Server Architecture Tutorial
3. `node-js-socket-io-authentication-tutorial` — Node.js Socket.IO Authentication Tutorial
4. `how-ai-tools-for-students-actually-work-in-2026` — How AI Tools for Students Actually Work in 2026
5. `how-to-set-up-circleci-for-a-node-js-app-with-test-reports` — How to Set Up CircleCI for a Node.js App With Test Reports
6. `message-queues-explained-kafka-rabbitmq-and-when-to-use-which` — Message Queues Explained — Kafka, RabbitMQ, and When to Use Which
7. `why-i-moved-from-monolithic-to-microservices-for-my-youtube-like-platform` — Why I Moved From Monolithic to Microservices for My YouTube-Like Platform

## Maintenance Tip
Run a quick GraphQL query against `https://gql.hashnode.com` locally anytime to refresh all 36+ slugs:
```bash
curl -sL -X POST https://gql.hashnode.com \
  -H "Content-Type: application/json" \
  -d '{"query":"{ publication(host: \"kanchannath.hashnode.dev\") { posts(first: 50) { edges { node { title slug publishedAt } } } } }"}'
```
