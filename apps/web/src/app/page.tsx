import { ChatInterface } from "@/components/dashboard/ChatInterface"
import { FileUpload } from "@/components/dashboard/FileUpload"
import { InsightsWidget } from "@/components/dashboard/InsightsWidget"
import { SubscriptionPage, AnalyticsDashboard } from "@/components/dashboard/AdminViews"

export default function DashboardPage() {
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto space-y-8">
        <header className="mb-8">
          <h1 className="text-3xl font-bold tracking-tight text-gray-900">Business Co-Pilot Dashboard</h1>
          <p className="text-gray-500 mt-2">Analyze your data and get AI-powered insights.</p>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          {/* Sidebar / Tools */}
          <div className="lg:col-span-4 space-y-6">
            <FileUpload />
            <InsightsWidget />
          </div>

          {/* Main Chat Area */}
          <div className="lg:col-span-8">
            <ChatInterface />
          </div>
        </div>

        <div className="border-t pt-12">
           <SubscriptionPage />
           <AnalyticsDashboard />
        </div>
      </div>
    </div>
  )
}
