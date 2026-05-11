import "dotenv/config";
import bs58 from "bs58";
import {
  Connection,
  Keypair,
  PublicKey,
  SystemProgram,
  Transaction,
  sendAndConfirmTransaction
} from "@solana/web3.js";

const MEMO_PROGRAM_ID = new PublicKey("MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr");
const rpcUrl = process.env.RPC_URL || "https://api.devnet.solana.com";

function requiredEnv(name) {
  const value = process.env[name];
  if (!value || value.trim() === "") {
    throw new Error(`Missing ${name} in .env`);
  }
  return value.trim();
}

function readKeypair() {
  const rawSecret = requiredEnv("SOLANA_SECRET_KEY");

  if (rawSecret.startsWith("[")) {
    return Keypair.fromSecretKey(Uint8Array.from(JSON.parse(rawSecret)));
  }

  return Keypair.fromSecretKey(bs58.decode(rawSecret));
}

function readLamports() {
  const rawLamports = process.env.AMOUNT_LAMPORTS?.trim();
  const rawSol = process.env.AMOUNT_SOL?.trim();

  if (rawLamports) {
    if (!/^[0-9]+$/.test(rawLamports)) {
      throw new Error("AMOUNT_LAMPORTS must be a whole number, for example 123456");
    }
    return validateLamports(BigInt(rawLamports));
  }

  if (rawSol) {
    return parseSolToLamports(rawSol);
  }

  throw new Error("Missing AMOUNT_LAMPORTS or AMOUNT_SOL in .env");
}

function validateLamports(lamports) {
  if (lamports <= 0n) {
    throw new Error("Amount must be greater than 0 lamports");
  }
  if (lamports > BigInt(Number.MAX_SAFE_INTEGER)) {
    throw new Error("Amount is too large for this helper script");
  }

  return Number(lamports);
}

function parseSolToLamports(rawSol) {
  if (!/^[0-9]+(\.[0-9]+)?$/.test(rawSol)) {
    throw new Error("AMOUNT_SOL must be a decimal number, for example 0.000123456");
  }

  const [wholePart, fractionalPart = ""] = rawSol.split(".");
  if (fractionalPart.length > 9) {
    throw new Error("AMOUNT_SOL has more than 9 decimal places, so it cannot be represented exactly in lamports");
  }

  const lamportsText = `${wholePart}${fractionalPart.padEnd(9, "0")}`;
  if (!/^[0-9]+$/.test(lamportsText)) {
    throw new Error("AMOUNT_LAMPORTS must be a whole number, for example 123456");
  }

  return validateLamports(BigInt(lamportsText));
}

const payer = readKeypair();
const vault = new PublicKey(requiredEnv("VAULT_ADDRESS"));
const lamports = readLamports();
const memoCode = requiredEnv("MEMO_CODE");

const connection = new Connection(rpcUrl, "confirmed");
const balance = await connection.getBalance(payer.publicKey, "confirmed");

if (balance <= lamports + 5000) {
  throw new Error(
    `Wallet balance is too low. Need more than ${lamports + 5000} lamports including fees, but found ${balance}.`
  );
}

const transaction = new Transaction().add(
  SystemProgram.transfer({
    fromPubkey: payer.publicKey,
    toPubkey: vault,
    lamports
  }),
  {
    keys: [],
    programId: MEMO_PROGRAM_ID,
    data: Buffer.from(memoCode, "utf8")
  }
);

console.log("Sending Devnet transaction...");
console.log(`From:   ${payer.publicKey.toBase58()}`);
console.log(`To:     ${vault.toBase58()}`);
console.log(`Amount: ${lamports} lamports`);
console.log(`Memo:   ${memoCode}`);

const signature = await sendAndConfirmTransaction(connection, transaction, [payer], {
  commitment: "confirmed"
});

console.log("");
console.log("Transaction Signature / TxID:");
console.log(signature);
console.log("");
console.log(`Explorer: https://explorer.solana.com/tx/${signature}?cluster=devnet`);
