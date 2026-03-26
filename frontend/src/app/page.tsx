'use client';

import Image from "next/image";
import styles from './page.module.css';

import { Button } from "@/components/ui/button";
import Link from "next/link";

export default function LandingPage() {

    return (

        <main className={`${styles.containerBlue} min-h-screen w-full flex items-center`} >
            <div className="container mx-auto px-6 flex flex-col items-center lg:items-start justify-center">

                <div className="flex flex-col items-center lg:items-start gap-8">
                    {/* LOGO or IMAGE of BPAT AAI */}
                    <div className="relative">

                        <Image
                            src="/images/AAI-BPAT-WO-Logo.png"
                            alt="AAI Logo"
                            width={1000}
                            height={1000}
                            // Image sizes: Mobile (280px) -> Tablet (400px) -> Desktop (600px)
                            className="w-[280px] sm:w-[400px] lg:w-[600px] h-auto object-contain"
                            priority
                        />
                    </div>
                </div>

                <div className="flex flex-row gap mt-15!">
                    <Link href="/employee-login">
                        <Button className='lg:ms-20! me-5! w-32 sm:w-40 h-12 rounded-4xl bg-[#F75C03] hover:bg-[#d95002] text-white text-xl font-bold'>
                            Log In
                        </Button>
                    </Link>

                    <Link href="/register">
                        <Button className='w-32 sm:w-40 h-12 rounded-2xl bg-transparent border-2 border-[#F75C03] text-[#F75C03] hover:bg-white/10 text-xl font-bold'>
                            Sign Up
                        </Button>
                    </Link>

                </div>

            </div >
        </ main>
    );
}


