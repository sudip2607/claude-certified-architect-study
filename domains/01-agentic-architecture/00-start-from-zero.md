# Start From Zero: What You Are Actually Learning

**Time:** 20 minutes  
**Assumed knowledge:** None  
**Goal:** Understand the words you will see throughout this course before writing or evaluating code.

---

## The Big Picture

Claude is an AI that can read a request and generate a helpful response. Sometimes a written response is enough. Sometimes it needs to **do** something: look up an order, search a file, or calculate a total.

The certification is about designing systems that let Claude do those things **reliably and safely**.

You do not need to know every technical term now. Start with this simple mental model:

```text
Person asks a question
        ↓
Claude thinks about what is needed
        ↓
Claude either answers, or asks a program to perform one small action
        ↓
The program returns a result
        ↓
Claude uses that result to give the person a useful answer
```

That repeatable process is called an **agentic loop**. It is the first major idea in this course.

---

## Five Words To Know

### 1. Model

A **model** is the part of the system that understands language and produces a response. In this course, Claude is the model.

Think of it as a thoughtful colleague who can read, write, and reason, but cannot automatically open your company database or send a refund.

### 2. Prompt

A **prompt** is the instruction or question you give the model.

Example:

```text
Customer: "Where is my order?"
```

Good prompts include the facts the model needs and a clear job to do. A prompt is guidance, not a guarantee. For critical rules, software must enforce the rule too.

### 3. Tool

A **tool** is a small program Claude is allowed to ask for help from.

Example:

```text
Tool name: lookup_order
Job: Find an order using its order number
Input: order_id
Output: delivery status, delivery date, and order total
```

The tool does one clear job. Claude decides whether the tool is useful; your application decides whether the request is safe and then runs it.

### 4. Context

**Context** is the information Claude can see while responding: the user request, the conversation so far, the available tools, and previous tool results.

If a tool says an order was delivered yesterday, that result must be sent back to Claude. Otherwise, Claude cannot reliably use the fact in its final answer.

### 5. Validation

**Validation** means checking whether an input or output meets rules before relying on it.

For example, before processing a refund, code should check that the customer was identified, the order exists, the refund is allowed, and the amount is within the permitted limit.

---

## A Concrete Example

Imagine that a customer says: "Can I get a refund for order ORD-42?"

1. Your application sends the message to Claude along with the available tools.
2. Claude asks to use `lookup_order`.
3. Your application runs that tool and finds that ORD-42 cost $75 and was delivered 12 days ago.
4. Your application sends the result back to Claude.
5. Claude asks to use `check_refund_policy`.
6. The policy tool says a full refund is allowed within 30 days.
7. Claude can now explain that the order is eligible and ask whether the customer wants to continue.

Notice what Claude **did not** do: it did not guess the delivery date, invent a policy, or send money without checks.

---

## First Check: Explain It Back

Before moving on, answer these without looking above:

1. What is the difference between Claude (the model) and a tool?
2. Why must a tool result be put back into the context?
3. Why is a prompt alone not enough for a rule such as "refunds above $500 need approval"?

### Answers

1. Claude reasons about the request; a tool performs a specific action or retrieves external information.
2. Claude needs the result in its context to reason accurately about what happened next.
3. A prompt can influence behavior but cannot enforce a mandatory business rule. Your program must validate and block unsafe actions.

---

## Where To Go Next

You now have enough vocabulary to read **Agentic Loop Fundamentals**. Do not worry about memorizing the code on the first pass. Focus first on the story: request, decision, tool, result, and response.

Next lesson: [Agentic Loop Fundamentals](./01-agentic-loop-fundamentals.md)
