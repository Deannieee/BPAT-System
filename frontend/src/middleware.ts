// ai generated
// src/middleware.ts
import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";

export function middleware(request: NextRequest) {
  const roleId = request.cookies.get("role_id")?.value;

  // If a user is already logged in and hits the landing page, send them to their dashboard
  if (request.nextUrl.pathname === "/" && roleId) {
    if (roleId === "1")
      return NextResponse.redirect(new URL("/dashboard", request.url));
    if (roleId === "2")
      return NextResponse.redirect(new URL("/admin-home", request.url));
    if (roleId === "3")
      return NextResponse.redirect(new URL("/user-home", request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: ["/((?!_next/static|_next/image|favicon.ico).*)"],
};
