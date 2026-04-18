"use client";

import { motion } from "framer-motion";
import { Upload, Users, FileCheck, Download, Shield, Star, Share } from "lucide-react";

const steps = [
  {
    icon: Upload,
    title: "Connect Your Accounts",
    description: "Securely link your Stripe, PayPal, or bank accounts with bank-grade encryption",
    color: "from-blue-500 to-blue-600",
  },
  {
    icon: Users,
    title: "Smart Categorization",
    description: "AI-powered system automatically categorizes your transactions and income sources",
    color: "from-purple-500 to-purple-600",
  },
  {
    icon: FileCheck,
    title: "Verify & Process",
    description: "Our verification engine cross-references and validates all income data",
    color: "from-orange-500 to-orange-600",
  },
  {
    icon: Download,
    title: "Download Reports",
    description: "Generate professional PDF reports with your branding and verifiable checksums",
    color: "from-green-500 to-green-600",
  },
];

const features = [
  {
    icon: Shield,
    title: "Bank-Grade Security",
    description: "256-bit encryption and SOC 2 Type II compliant infrastructure",
  },
  {
    icon: Star,
    title: "Professional Quality",
    description: "Reports designed by financial experts for maximum credibility",
  },
  {
    icon: Share,
    title: "Instant Shareable",
    description: "One-click sharing with unique verification links and expiry controls",
  },
];

export function HowItWorks() {
  return (
    <section className="py-24 bg-white">
      <div className="container mx-auto px-4">
        <div className="max-w-4xl mx-auto text-center mb-16">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            viewport={{ once: true }}
          >
            <h2 className="text-3xl md:text-4xl font-bold tracking-tight text-slate-900 mb-4">
              Turn Your Income Data Into 
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-orange-600 to-orange-500"> Credibility</span>
            </h2>
            <p className="text-xl text-slate-600 max-w-2xl mx-auto">
              From messy transactions to professional verification reports in minutes, not weeks.
            </p>
          </motion.div>
        </div>

        <div className="mb-20">
          <div className="max-w-6xl mx-auto">
            <div className="grid gap-8 lg:grid-cols-4 md:grid-cols-2">
              {steps.map((step, index) => (
                <motion.div
                  key={step.title}
                  initial={{ opacity: 0, y: 30 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.5, delay: index * 0.1 }}
                  viewport={{ once: true }}
                  className="relative group"
                >
                  <div className="absolute inset-0 bg-gradient-to-br opacity-0 group-hover:opacity-10 transition-opacity rounded-xl" style={{ background: `linear-gradient(to right bottom, var(--tw-gradient-stops))` }}></div>
                  <div className="relative bg-white rounded-xl border border-slate-200 p-6 hover:border-orange-200 transition-colors">
                    <div className="mb-4">
                      <div className={`w-14 h-14 bg-gradient-to-br ${step.color} rounded-xl flex items-center justify-center text-white`}>
                        <step.icon className="w-7 h-7" />
                      </div>
                    </div>
                    <h3 className="font-semibold text-lg text-slate-900 mb-2">{step.title}</h3>
                    <p className="text-slate-600 text-sm leading-relaxed">{step.description}</p>
                    <div className="mt-4 flex items-center justify-between">
                      <div className="w-8 h-8 bg-slate-100 rounded-full flex items-center justify-center text-sm font-bold text-slate-600">
                        {index + 1}
                      </div>
                      <div className="h-0.5 flex-1 mx-4 bg-slate-100"></div>
                    </div>
                  </div>
                </motion.div>
              ))}
            </div>
          </div>
        </div>

        <div className="border-t border-slate-200 pt-16">
          <div className="max-w-5xl mx-auto">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5 }}
              viewport={{ once: true }}
              className="text-center mb-12"
            >
              <h3 className="text-2xl font-bold text-slate-900 mb-4">
                Why Professionals Choose InVerify
              </h3>
            </motion.div>
            <div className="grid md:grid-cols-3 gap-8">
              {features.map((feature, index) => (
                <motion.div
                  key={feature.title}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.5, delay: index * 0.1 }}
                  viewport={{ once: true }}
                  className="flex items-start gap-4"
                >
                  <div className="w-10 h-10 bg-orange-100 text-orange-600 rounded-lg flex items-center justify-center flex-shrink-0">
                    <feature.icon className="w-5 h-5" />
                  </div>
                  <div>
                    <h4 className="font-semibold text-slate-900 mb-1">{feature.title}</h4>
                    <p className="text-slate-600 text-sm">{feature.description}</p>
                  </div>
                </motion.div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}