import "dotenv/config";
import bs58 from "bs58";
import { Connection, Keypair, LAMPORTS_PER_SOL } from "@solana/web3.js";

const rpcUrl = process.env.RPC_URL || "https://api.devnet.solana.com";

function readKeypair() {
  const rawSecret = process.env.SOLANA_SECRET_KEY;
  if (!rawSecret) {
    throw new Error("Missing SOLANA_SECRET_KEY in .env");
  }

  const trimmed = rawSecret.trim();
  if (trimmed.startsWith("[")) {
    return Keypair.fromSecretKey(Uint8Array.from(JSON.parse(trimmed)));
  }

  return Keypair.fromSecretKey(bs58.decode(trimmed));
}

const payer = readKeypair();
const connection = new Connection(rpcUrl, "confirmed");
const balanceLamports = await connection.getBalance(payer.publicKey, "confirmed");

console.log(`Wallet: ${payer.publicKey.toBase58()}`);
console.log(`Balance: ${balanceLamports} lamports`);
console.log(`Balance: ${balanceLamports / LAMPORTS_PER_SOL} SOL`);

