"use client"

import { useEffect, useState } from "react"
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card"
import { AlertTriangle, TrendingUp, TrendingDown, Lightbulb, Loader2 } from "lucide-react"
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

interface Insight {
  title: string
  description: string
  root_cause?: string
  type: "positive" | "negative" | "neutral"
}

interface Recommendation {
  title: string
  description: string
}

export function InsightsWidget() {
  const [data, setData] = useState<{ insights: Insight[], recommendations: Recommendation[] } | null>(null)
  const [loading, setLoading] = useState(false)
  const [isClient, setIsClient] = useState(false)

  useEffect(() => {
    setIsClient(true)
  }, [])

  const fetchInsights = async () => {
    setLoading(true)
    try {
      const res = await fetch("http://localhost:4000/api/insights/dashboard")
      if (res.ok) {
        const json = await res.json()
        setData(json)
      }
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader className="flex flex-row items-center justify-between">
          <div>
            <CardTitle>Automated Insights</CardTitle>
            <CardDescription>AI-detected anomalies and trends</CardDescription>
          </div>
          <button 
            onClick={fetchInsights}
            className="text-sm text-blue-600 hover:underline disabled:opacity-50"
            disabled={loading}
          >
            {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : "Refresh Analysis"}
          </button>
        </CardHeader>
        <CardContent className="space-y-4">
          {!data && !loading && (
            <p className="text-sm text-gray-500 text-center py-4">
              Click "Refresh Analysis" to scan your data.
            </p>
          )}

          {data?.insights?.map((insight, i) => (
            <div key={i} className="flex flex-col gap-3 p-3 bg-gray-50 rounded-lg">
              <div className="flex items-start gap-3">
                {insight.type === "negative" ? (
                  <AlertTriangle className="w-5 h-5 text-red-500 shrink-0" />
                ) : insight.type === "positive" ? (
                  <TrendingUp className="w-5 h-5 text-green-500 shrink-0" />
                ) : (
                  <TrendingDown className="w-5 h-5 text-gray-500 shrink-0" />
                )}
                <div>
                  <h4 className="font-medium text-sm">{insight.title}</h4>
                  <p className="text-xs text-gray-600 mt-1">{insight.description}</p>
                  {insight.root_cause && (
                    <div className="mt-2 p-2 bg-white rounded border border-gray-100">
                      <span className="text-xs font-semibold text-gray-700">Root Cause: </span>
                      <span className="text-xs text-gray-600">{insight.root_cause}</span>
                    </div>
                  )}
                </div>
              </div>
              
              {/* Mock Chart Rendering based on Insight Type */}
              {isClient && (
                <div className="h-40 w-full mt-2">
                   <ResponsiveContainer width="100%" height="100%">
                      <BarChart data={[
                        { name: 'Jan', value: 400 },
                        { name: 'Feb', value: 300 },
                        { name: 'Mar', value: insight.type === 'negative' ? 200 : 600 },
                        { name: 'Apr', value: insight.type === 'negative' ? 150 : 800 },
                      ]}>
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey="name" fontSize={12} />
                        <YAxis fontSize={12} />
                        <Tooltip />
                        <Bar dataKey="value" fill={insight.type === 'negative' ? '#ef4444' : '#22c55e'} />
                      </BarChart>
                   </ResponsiveContainer>
                </div>
              )}
            </div>
          ))}
        </CardContent>
      </Card>

      {data?.recommendations?.length ? (
        <Card className="bg-blue-50/50 border-blue-100">
          <CardHeader>
            <CardTitle className="text-blue-700 flex items-center gap-2">
              <Lightbulb className="w-5 h-5" />
              Recommended Actions
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {data.recommendations.map((rec, i) => (
              <div key={i} className="flex gap-3">
                <div className="w-6 h-6 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center shrink-0 text-xs font-bold">
                  {i + 1}
                </div>
                <div>
                  <h4 className="font-medium text-sm text-blue-900">{rec.title}</h4>
                  <p className="text-xs text-blue-700 mt-1">{rec.description}</p>
                </div>
              </div>
            ))}
          </CardContent>
        </Card>
      ) : null}
    </div>
  )
}
