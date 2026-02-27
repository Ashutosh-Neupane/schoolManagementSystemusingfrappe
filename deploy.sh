#!/bin/bash

set -e

echo "╔══════════════════════════════════════════════════════════════════════╗"
echo "║                                                                      ║"
echo "║              🎓 School SaaS - Docker Deployment                     ║"
echo "║                                                                      ║"
echo "╚══════════════════════════════════════════════════════════════════════╝"
echo ""

# Stop and remove old containers
echo "📦 Stopping existing containers..."
docker compose down -v

echo ""
echo "🗑️  Cleaning up old data..."
docker volume prune -f

echo ""
echo "🔨 Building Docker images with School SaaS app..."
docker compose build --no-cache

echo ""
echo "🚀 Starting services..."
docker compose up -d

echo ""
echo "⏳ Waiting for services to start..."
sleep 10

echo ""
echo "✅ Deployment complete!"
echo ""
echo "📊 Service Status:"
docker compose ps

echo ""
echo "═══════════════════════════════════════════════════════════════════════"
echo ""
echo "🌐 Access your School SaaS system:"
echo "   URL: http://localhost:8080"
echo "   Username: Administrator"
echo "   Password: admin"
echo ""
echo "📝 To view logs:"
echo "   docker compose logs -f"
echo ""
echo "📝 To view specific service logs:"
echo "   docker compose logs -f create-site"
echo ""
echo "⏳ First run takes 5-10 minutes for complete setup..."
echo "   Monitor progress: docker compose logs -f create-site"
echo ""
echo "═══════════════════════════════════════════════════════════════════════"
echo ""
