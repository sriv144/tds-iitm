# Question 3 - Damaged QR Forensics: Solana Devnet Trace

## Final answer to submit

Submit this JSON:

```json
{
  "from": "xPRyaqCWiVvrj73PNXpQfLRqW37LSY85YNDToRCMrKn",
  "to": "BCJCAvSV89tnGqhFSG2uD8azeQLQ5Hypn9CQyWEN7VEH",
  "amount": "0.015646"
}
```

## What this question is asking

The assignment gives a broken QR code and a Solana transaction signature with 7 missing characters.

The QR code hides those 7 missing characters. After we recover them, we put them into the signature, look up the Solana Devnet transaction, and submit only:

1. The sender wallet address.
2. The receiver wallet address.
3. The amount transferred.

## Important recovered values

The QR payload is:

```text
bkU8txS
```

The masked signature was:

```text
4dbpjPcQc2cgJe4Cj6QdwZmsXjxS6TRxjiLA7mY2vBQrGcZd-------EtqPZhZoAvoWgWYTCSPuA9f1FA3xqWbLE
```

After inserting the QR payload, the full transaction signature is:

```text
4dbpjPcQc2cgJe4Cj6QdwZmsXjxS6TRxjiLA7mY2vBQrGcZdbkU8txSEtqPZhZoAvoWgWYTCSPuA9f1FA3xqWbLE
```

## ELI15 step-by-step solution

### Step 1: Download the QR portal page

The portal iframe was saved as:

```text
C:\Users\sriva\OneDrive\Documents\TDS\proj2\q3\questionData.html
```

This page contains the damaged QR code as SVG.

### Step 2: Understand the trick

The QR code is not actually destroyed in the SVG data. The black QR squares are still present, but a white triangle is drawn on top:

```html
<polygon points="0,0 406,0 0,406" fill="#ffffff"/>
```

So the repair is simply: keep the black QR squares, remove the white triangle.

### Step 3: Decode the repaired QR

After removing the white triangle and decoding the QR, the hidden 7-character text is:

```text
bkU8txS
```

### Step 4: Complete the transaction signature

Put `bkU8txS` into the 7-character gap:

```text
4dbpjPcQc2cgJe4Cj6QdwZmsXjxS6TRxjiLA7mY2vBQrGcZdbkU8txSEtqPZhZoAvoWgWYTCSPuA9f1FA3xqWbLE
```

### Step 5: Query Solana Devnet

Use `getTransaction` with `jsonParsed` encoding. The transaction contains a `system` transfer instruction.

The parsed transfer says:

```text
source:      xPRyaqCWiVvrj73PNXpQfLRqW37LSY85YNDToRCMrKn
destination: BCJCAvSV89tnGqhFSG2uD8azeQLQ5Hypn9CQyWEN7VEH
lamports:    15646000
```

### Step 6: Convert lamports to SOL

Solana uses:

```text
1 SOL = 1,000,000,000 lamports
```

So:

```text
15646000 / 1000000000 = 0.015646 SOL
```

### Step 7: Submit the JSON

Submit exactly:

```json
{
  "from": "xPRyaqCWiVvrj73PNXpQfLRqW37LSY85YNDToRCMrKn",
  "to": "BCJCAvSV89tnGqhFSG2uD8azeQLQ5Hypn9CQyWEN7VEH",
  "amount": "0.015646"
}
```

## Verification

Transaction signature:

```text
4dbpjPcQc2cgJe4Cj6QdwZmsXjxS6TRxjiLA7mY2vBQrGcZdbkU8txSEtqPZhZoAvoWgWYTCSPuA9f1FA3xqWbLE
```

Solana Explorer:

```text
https://explorer.solana.com/tx/4dbpjPcQc2cgJe4Cj6QdwZmsXjxS6TRxjiLA7mY2vBQrGcZdbkU8txSEtqPZhZoAvoWgWYTCSPuA9f1FA3xqWbLE?cluster=devnet
```

