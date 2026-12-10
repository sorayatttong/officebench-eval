import { CloudAgentClient } from "@fictional/cloudagent-sdk";

const client = new CloudAgentClient({
  baseUrl: process.env.CLOUDAGENT_MOCK_URL ?? "http://127.0.0.1:4517",
  token: process.env.CLOUDAGENT_EXAMPLE_TOKEN ?? "EXAMPLE_TOKEN_DO_NOT_USE"
});

async function main() {
  const job = await client.jobs.create({
    queue: "interactive",
    image: "registry.local/cloudagent/hello:1.0",
    command: ["node", "hello.js"],
    timeoutSeconds: 960
  });

  console.log(`created job ${job.job_id} on ${job.runnerRef}`);
}

main().catch((err) => {
  console.error("quickstart failed", err.code, err.message);
  process.exitCode = 1;
});
