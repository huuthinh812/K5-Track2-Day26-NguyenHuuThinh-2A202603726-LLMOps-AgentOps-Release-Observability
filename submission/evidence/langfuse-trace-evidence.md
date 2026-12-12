# Langfuse API evidence

Live project observations for the Day26 lab. This file contains only the listed trace IDs and selected fields.

## CP1 Example 1

Trace ID: b14181bfad6922bb5aceb047b2d10582

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| invocation [hello_app] | CHAIN |  | invocation [hello_app] |  | 0 | 0 |
| agent_run [hello_agent] | AGENT | 3a2d4ce487fc3b25 |  |  | 0 | 0 |
| call_llm | GENERATION | 72f85d1ddcebe4e2 |  |  | 44 | 10 |
| say_hello | TOOL | 72f85d1ddcebe4e2 |  |  | 0 | 0 |
| call_llm | GENERATION | 72f85d1ddcebe4e2 |  |  | 71 | 4 |

## CP1 Example 2

Trace ID: af89e8101e5c9cbb5c830416b2ff9df1

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| invocation [hello_app] | CHAIN |  | hello-agent-request |  | 0 | 0 |
| agent_run [hello_agent] | AGENT | 8cb1d1f847050275 | hello-agent-request |  | 0 | 0 |
| call_llm | GENERATION | 802684c3550a71e9 | hello-agent-request |  | 44 | 10 |
| say_hello | TOOL | 802684c3550a71e9 | hello-agent-request |  | 0 | 0 |
| call_llm | GENERATION | 802684c3550a71e9 | hello-agent-request |  | 71 | 4 |

Tags: cookbook, google-adk

Metadata: example = named-trace

## CP1 Example 3

Trace ID: df012dbf5c2e9323c2245c406226cdea

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| invoke_workflow research_pipeline | CHAIN | ad3599c7e9f4a47a | research-pipeline |  | 0 | 0 |
| invocation [hello_app] | CHAIN |  | research-pipeline |  | 0 | 0 |
| agent_run [researcher] | AGENT | c08055541b16f4b0 | research-pipeline |  | 0 | 0 |
| call_llm | GENERATION | 01d903c5349d38db | research-pipeline |  | 20 | 54 |
| agent_run [writer] | AGENT | c08055541b16f4b0 | research-pipeline |  | 0 | 0 |
| call_llm | GENERATION | 1f09464832aeb53b | research-pipeline |  | 120 | 38 |

## CP1 Example 4

Trace ID: 22f5094493128bd282d32dfe38719af5

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| adk-request | SPAN | 5b54969021bccddc | adk-request |  | 0 | 0 |
| invocation [hello_app] | CHAIN | a139ec831ce82a1a |  |  | 0 | 0 |
| agent_run [hello_agent] | AGENT | 0b8e7885dca01ca6 |  |  | 0 | 0 |
| call_llm | GENERATION | 7f8e354a779ffebf |  |  | 44 | 10 |
| say_hello | TOOL | 7f8e354a779ffebf |  |  | 0 | 0 |
| call_llm | GENERATION | 7f8e354a779ffebf |  |  | 71 | 4 |

Score: user-feedback = 1 (NUMERIC). The answer was helpful.

## CP2 v1 T021

Trace ID: a7cf349d426970fbe5fc0d341bd92b06

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| triage | GENERATION |  | triage:eval-main | v1-417e8368 | 185 | 61 |

## CP2 v1 T022

Trace ID: 1a4d9a7d54ac3759a6aeaa7ef6d1e743

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| triage | GENERATION |  | triage:eval-main | v1-417e8368 | 172 | 57 |

## CP4 v2 T021

Trace ID: 5023073b0604af0b727a7f06ab3c5cdf

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| triage | GENERATION |  | triage:candidate | cand-e0595250 | 298 | 61 |

## CP5 hotfix T021

Trace ID: 5bcbbbad6585daf17e5888a38939c10d

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| triage | GENERATION |  | triage:candidate | cand-a6c8b5cc | 298 | 61 |

## CP5 hotfix T026

Trace ID: 11e26e826e484a3c094ed58fbc22ab14

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| triage | GENERATION |  | triage:candidate | cand-a6c8b5cc | 287 | 62 |

## CP5 production v3 T021

Trace ID: b55f443fabb4e7c54f96771c9f48ba1a

| Name | Type | Parent ID | Trace name | Version | Input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: |
| triage | GENERATION |  | triage:eval-main | v3-a6c8b5cc | 298 | 61 |
