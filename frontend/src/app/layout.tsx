import "./globals.css";
import NotificationContainer from "@/components/toasts/NotificationContainer";

export const metadata = {
  title: "AAI - BPAT",
  description: "Behavioral and Performance Assessment Test System",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      </head>
      <body>
        {children}
        <NotificationContainer />
      </body>
    </html>
  );
}
