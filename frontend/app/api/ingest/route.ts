import { NextRequest, NextResponse } from "next/server";


// Proxies POST /api/ingest → FastAPI POST /ingest
// Forwards multipart PDF upload to ${API_URL}/ingest
export async function POST(request: NextRequest) {
  return NextResponse.json({});
}
